from __future__ import annotations

import argparse
import json
import sqlite3
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path
from tempfile import TemporaryDirectory

import jsonschema
from ldraw.errors import PartError

from .builder import build_plan, load_plan, rotation
from .common import ROOT, DATA, tool_path, atomic_write, database_path, dumps, get_parts, jsonable, library_path, models_path, moved_to, shadow_paths
from .external import cad_check, render, prepare_glb, compare_bom
from .geometry import analyze_geometry, profiles
from .resources import search_spec, search_models, model_sections
from .validation import validate_file, validate_text
from .document import study_model, extract_section, physical_context, selected_source
from .connectivity import connection_report, metadata_summary, snap_report, apply_snap
from .workflow import build_checked, check_model, model_name, review as review_model


SPECIALIST = {"discover", "spaceship", "manual", "mechanism", "catalog", "design", "part-board", "index",
              "export-parts-descriptions", "spec", "sections", "study", "extract", "matrix", "profiles", "inspect",
              "bom", "compare-bom", "snap", "connectors", "cad-check", "glb"}


def positive(value):
    value = int(value)
    if value <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return value


def geometry_options(c, *, detail="full"):
    c.add_argument("--detail", choices=["summary", "full"], default=detail)
    c.add_argument("--contacts", choices=["auto", "all", "none"], default="auto", help="auto computes contacts for at most 500 physical placements; scope larger models to sections")
    c.add_argument("--limit", type=positive, default=200, help="Maximum instance/contact/pair/component rows (does not limit checks)")
    c.add_argument("--offset", type=int, default=0, help="First physical occurrence to display")
    c.add_argument("--max-instances", type=positive, default=100000, help="Physical expansion budget")


def geometry_settings(args):
    if args.offset < 0:
        raise ValueError("--offset must be nonnegative")
    return dict(detail=args.detail, contacts=args.contacts, output_limit=args.limit,
                pair_limit=args.limit, offset=args.offset, instance_limit=args.max_instances)


def output_options(c):
    shown = c.add_mutually_exclusive_group()
    shown.add_argument("--full", action="store_true", help="Print the complete report instead of the summary (--report always saves it)")
    shown.add_argument("--quiet", action="store_true", help="Print one line: verdict, counts and the first error")


def scope_options(c):
    c.add_argument("--section", help="Inspect only this FILE block and its dependency closure; indices become section-local")
    c.add_argument("--colour", type=int, help="Explicit inherited colour for a selected subassembly")


def flex_check_options(c):
    c.add_argument('--block', type=positive, help='Measure one SYNTH block (1-based); source checks still cover all')
    c.add_argument('--min-radius', type=float, help='Explicit geometric bend limit, LDU; not a material certification')
    c.add_argument('--max-turn', type=float, help='Maximum adjacent segment turn, degrees (useful for ribbed hose)')
    c.add_argument('--tube-radius', type=float, help='Measured round cross-section radius for clearance checks')
    c.add_argument('--min-separation', type=float, help='Minimum centreline separation between routes, LDU')
    c.add_argument('--length', type=float, help='Target segment-origin polyline length for a single hose, LDU')
    c.add_argument('--length-tolerance', type=float, default=1)
    c.add_argument('--obstacles', help='Rigid MPD/LDR in the constraints coordinate frame; conservative box checks')
    c.add_argument('--obstacle-section', help='Review this obstacle submodel in its local frame')


def flex_settings(args):
    return {key: getattr(args, key) for key in (
        'block', 'min_radius', 'max_turn', 'tube_radius', 'min_separation',
        'length', 'length_tolerance', 'obstacles', 'obstacle_section')}


def parser():
    p = argparse.ArgumentParser(
        description="Build and review LDraw assemblies from JSON plans. Reports are JSON.",
        epilog="Start with AGENTS.md: build PLAN, then review PLAN --outdir DIR. Specialist commands are hidden "
               "from this list and documented in their guides: " + ", ".join(sorted(SPECIALIST)) + ".")
    p.add_argument("--library", help="LDraw parts library root (default LDRAW_DIR, then LDRAWDIR, then data/ldraw)")
    shadows = p.add_mutually_exclusive_group()
    shadows.add_argument("--shadow", action="append", help="LDCad directory/zip/csl; repeatable, replaces LDRAW_SHADOW or ./data/offLibShadow")
    shadows.add_argument("--no-shadow", action="store_true", help="Disable external shadow metadata")
    commands = p.add_subparsers(dest="command", required=True, metavar="COMMAND")
    c = commands.add_parser("flex", help="Synthesize flexible MPD assets with lsynth-nova")
    flex = c.add_subparsers(dest="flex_command", required=True)
    flex.add_parser("types", help="List synthesis types, products and constraint parts")
    f = flex.add_parser('guide', help='Family-specific authoring, inspection and repair guidance')
    f.add_argument('type', nargs='?')
    f = flex.add_parser('hose', help='Author visible constraints from two outward-facing endpoints')
    f.add_argument('--start', nargs=3, type=float, required=True)
    f.add_argument('--start-direction', nargs=3, type=float, required=True)
    f.add_argument('--end', nargs=3, type=float, required=True)
    f.add_argument('--end-direction', nargs=3, type=float, required=True)
    f.add_argument('--lead', type=float, default=0, help='Straight fitting departure at both ends, in LDU')
    f.add_argument('--via', nargs=3, type=float, action='append', default=[])
    f.add_argument('--up', nargs=3, type=float, help='Consistent local Z for flat cables; not parallel to travel')
    f.add_argument('--type', default='TECHNIC_PNEUMATIC_HOSE_BEVELED')
    f.add_argument('--colour', type=int, default=4)
    f.add_argument('--output', required=True)
    f.add_argument('--force', action='store_true')
    f = flex.add_parser('check', help='Diagnose constraints and optionally their actual synthesized asset')
    f.add_argument('file')
    f.add_argument('--asset', help='Generated MPD with its matching flex manifest')
    flex_check_options(f)
    f.add_argument('--report', help='Save the JSON diagnostic report')
    f = flex.add_parser("build", help="Check constraints, synthesize and measure an MPD asset")
    f.add_argument("file")
    f.add_argument("--output", help="Default: SOURCE.mpd (SOURCE-flex.mpd for MPD input)")
    f.add_argument("--namespace", help="Unique asset prefix (default: output filename stem)")
    f.add_argument("--force", action="store_true")
    f.add_argument("--timeout", type=positive, default=90)
    f.add_argument("--no-cache", action="store_true", help="Run LSynth again even when synthesis inputs are unchanged")
    f.add_argument("--report", help="Save the JSON diagnostic report")
    flex_check_options(f)
    c = commands.add_parser("review", help="Build if needed, check geometry, render and compare BOMs in one folder")
    c.add_argument("file", help="JSON plan or existing MPD/LDR assembly")
    c.add_argument("--outdir", help="Dedicated artifact directory (default: SOURCE-review beside input)")
    c.add_argument("--force", action="store_true", help="Recompute even when the source and options are unchanged (a generated bundle is replaced either way)")
    c.add_argument("--no-render", action="store_true", help="Run checks without images; a failed hold saves its xray replay recipe")
    c.add_argument("--mujoco", action="store_true", help="Run the full MuJoCo interference, support and hold check (ordinary reviews run interference)")
    c.add_argument("--final", action="store_true", help="Check a finalized whole ai-NAME.mpd with MuJoCo and render all seven delivery views")
    c.add_argument("--draft", action="store_true", help="Also render a model that fails its checks, to see what is wrong")
    c.add_argument("--views", nargs="+", help="Views to render (default: home top front; --final: all seven)")
    c.add_argument("--timeout", type=positive, default=90)
    scope_options(c)
    geometry_options(c, detail="summary")
    output_options(c)
    c = commands.add_parser("examples", help="Find curated examples across families")
    c.add_argument("query", nargs="?", default="")
    c.add_argument("--limit", type=positive, default=5)
    c.add_argument("--scale", choices=["minifigure", "microscale"])
    c.add_argument("--details", action="store_true")
    c.add_argument("--family", help="Example family; validated when examples are searched")
    c.add_argument('--diversify', choices=['source','none'], help='Spaceship default: interleave source models; none preserves relevance order')
    from .knowledge import SCOPES, SEARCH_SCOPES
    c.add_argument("--scope", choices=SCOPES, default="default")
    c.add_argument("--full", action="store_true", help="Every recorded field, including hashes")
    c = commands.add_parser("knowledge", help="Search local agent guidance and registered examples without network access")
    knowledge = c.add_subparsers(dest="knowledge_command", required=True)
    k = knowledge.add_parser("search", help="Rank lessons and guide sections; documents with every query word first")
    k.add_argument("query")
    k.add_argument("--limit", type=positive, default=5)
    k.add_argument("--scope", choices=SEARCH_SCOPES, default="default", help="guidance: guide sections only")
    k.add_argument("--full", action="store_true", help="Every recorded field, including hashes")
    k.add_argument("--family")
    k.add_argument("--subject")
    k.add_argument("--technique")
    k.add_argument('--diversify', choices=['source','none'], help='Spaceship family defaults to source diversity; otherwise relevance order')
    k = knowledge.add_parser("show", help="Read a lesson (ID or qualified alias), a guide (its path) or one guide section with its subsections (path#anchor)")
    k.add_argument("id")
    k.add_argument("--family")
    k.add_argument("--full", action="store_true", help="Every recorded field, including hashes")
    c = commands.add_parser("discover", help="Find, measure and visually review parts, source models and submodels")
    discovery = c.add_subparsers(dest="discovery_command", required=True)
    d = discovery.add_parser("index", help="Build a local typed index from the three Jev fields and actual source headers")
    d.add_argument("--refresh", action="store_true")
    d = discovery.add_parser("search", help="Rank eligible references, inspect contents and diversify the shortlist")
    d.add_argument("kind", choices=["parts", "models", "submodels"])
    d.add_argument("query")
    d.add_argument("--engine", choices=["jev", "fts"], default="jev")
    d.add_argument("--limit", type=positive, default=10)
    d.add_argument("--pool", type=positive, default=60)
    d.add_argument("--candidates", type=int, default=500, help="Jev candidate budget; 0 scores all eligible records")
    d.add_argument("--all-families", action="store_true", help="Include Technic and other product families")
    d.add_argument("--construction", choices=['system', 'all', 'technic-structure', 'mechanism'],
                   help="Construction scope; Technic structure filters the selected section and its BOM")
    d.add_argument("--min-parts", type=int, default=2)
    d.add_argument("--max-parts", type=positive)
    d.add_argument("--max-technic-share", type=float, default=0.5)
    d.add_argument("--parent-cap", type=positive, default=2)
    d.add_argument("--yes")
    d.add_argument("--no")
    d.add_argument("--report")
    d = discovery.add_parser("show", help="Resolve a stable identity and inspect its dependencies and BOM")
    d.add_argument("id")
    d = discovery.add_parser("recipe", help="List or export selected parameterized construction recipes")
    d.add_argument("name", nargs='?')
    d.add_argument("--height", type=int)
    d.add_argument("--colour", type=int)
    d.add_argument("--accent", type=int)
    d.add_argument("--output")
    d.add_argument("--force", action="store_true")
    d = discovery.add_parser("parts", help="Suggest actual parts from the constructions in a saved search report")
    d.add_argument("results")
    d.add_argument("--limit", type=positive, default=20)
    d = discovery.add_parser("prepare", help="Extract, measure and render one reference card")
    d.add_argument("id")
    d.add_argument("--outdir", required=True)
    d.add_argument("--views", nargs='+', default=["home","front","right","top"])
    d.add_argument("--colour", type=int, default=7)
    d.add_argument("--contacts", choices=["none","auto","all"], default="none")
    d.add_argument("--refresh", action="store_true")
    d = discovery.add_parser("catalog", help="Build a resumable visual catalog from a manifest or saved search")
    d.add_argument("manifest")
    d.add_argument("--outdir", required=True)
    d.add_argument("--views", nargs='+', default=["home","front","right","top"])
    d.add_argument("--contacts", choices=["none","auto","all"], default="none")
    d.add_argument("--refresh", action="store_true")
    d.add_argument("--jobs", type=int, choices=[1,2,3,4], default=1, help="Independent renderer processes; each owns separate CAD and geometry state")
    d = discovery.add_parser("review", help="Record the agent's visual review after opening the rendered images")
    d.add_argument("id")
    d.add_argument("--catalog", required=True)
    d.add_argument("--decision", choices=["reuse","adapt","technique","reject"], required=True)
    d.add_argument("--note", required=True)
    d.add_argument("--viewed-views", nargs='+', required=True, help="Only the rendered views you actually opened and inspected")
    d = discovery.add_parser("example", help="Export a reviewed reference as an editable example with a placement guide")
    d.add_argument("id")
    d.add_argument("--catalog", required=True)
    d.add_argument("--output", required=True)
    d.add_argument("--title", required=True)
    d.add_argument("--lesson", required=True)
    d.add_argument("--placement-notes", required=True)
    d.add_argument("--scale", choices=["minifigure","microscale","display","unknown"], default="unknown")
    d.add_argument("--force", action="store_true")
    c = commands.add_parser('spaceship', help='Spacecraft briefs and construction studies selected for the requested design')
    ships = c.add_subparsers(dest='spaceship_command', required=True)
    for name in ('list', 'details'):
        d = ships.add_parser(name, help='Compare construction lessons across spacecraft sources' if name == 'list' else 'Compare cockpit, wing, engine and hull lessons across sources')
        d.add_argument('--limit', type=positive, default=8)
        d.add_argument('--diversify', choices=['source','none'], default='source')
    d = ships.add_parser('brief', help='Define spacecraft intent and compare references before selecting construction')
    d.add_argument('archetype', choices=['starfighter','freighter','capital-ship'])
    d.add_argument('--output')
    d.add_argument('--force', action='store_true')
    d = ships.add_parser('export', help='Export an explicitly selected construction; original scope and evidence gates apply')
    d.add_argument('name')
    d.add_argument('--outdir', required=True)
    d.add_argument('--force', action='store_true')
    for name, help_text in [
        ('manual', 'Study any source submodel through build pages and export it for an atlas'),
        ('mechanism', 'Study and reuse mechanisms from source and build pages; no motion analysis'),
    ]:
        c = commands.add_parser(name, help=help_text)
        m = c.add_subparsers(dest=name + '_command', required=True)
        if name == 'mechanism':
            m.add_parser('list', help='List the curated mechanism studies')
        d = m.add_parser('prepare', help='Extract a source assembly and make attributed step manuals')
        d.add_argument('file')
        d.add_argument('--section', required=True)
        d.add_argument('--outdir', required=True)
        d.add_argument('--title')
        if name == 'manual':
            d.add_argument('--notes', help='JSON study notes: lesson, construction, interfaces, parent_context, reuse_notes')
            d.add_argument('--overview', action='store_true', help='Render completed-model views; keep source step data for selecting smaller studies')
        else:
            d.add_argument('--operation', help='JSON notes: function, fixed, moving, input, output, parent_context, reuse_notes')
        d.add_argument('--views', nargs='+', default=['home','back'])
        d.add_argument('--colour', type=int, default=7)
        d.add_argument('--no-render', action='store_true')
        d.add_argument('--normalize-rotations', action='store_true')
        d.add_argument('--repair-bfc-comments', action='store_true')
        d.add_argument('--force', action='store_true')
        d.add_argument('--max-instances', type=positive, default=2000)
        d = m.add_parser('review', help='Record the build pages and final preview actually opened')
        d.add_argument('directory')
        d.add_argument('--images', nargs='+', required=True)
        d.add_argument('--note', required=True)
        d = m.add_parser('export', help='Copy a visually reviewed study and placement plan for adaptation')
        d.add_argument('reference', help='Prepared study directory' + (' or curated mechanism key' if name == 'mechanism' else ''))
        d.add_argument('--outdir', required=True)
        d.add_argument('--force', action='store_true')
    c = commands.add_parser('technic', help='Mechanism parts catalog, structural plans and joint/brace checks')
    t = c.add_subparsers(dest='technic_command', required=True)
    t.add_parser('list', help='List editable structural recipes')
    d = t.add_parser('catalog', help='Inventory mechanism parts, aliases, availability and review gaps')
    d.add_argument('query', nargs='?', default='')
    from .mechanism_catalog import FAMILIES
    d.add_argument('--family', choices=sorted(FAMILIES))
    d.add_argument('--model', help='Report every physical part reference used by this MPD/LDR')
    d.add_argument('--connectors', action='store_true', help='Include local connector evidence for every selected part; may be slower for the full catalog')
    d.add_argument('--limit', type=positive, default=20, help='Displayed rows; --output always saves all selected rows')
    d.add_argument('--output', help='Save the complete selected inventory JSON')
    d.add_argument('--force', action='store_true')
    d = t.add_parser('parts', help='Technic parts with ports: one in full, or the most used by role or words')
    d.add_argument('code', nargs='?')
    d.add_argument('--role', choices=['member', 'connector', 'shaft', 'retainer', 'gear', 'wheel', 'equipment', 'bridge'])
    d.add_argument('--query', help='Words that must appear in the description, e.g. "beam bent" or "cross block"')
    d.add_argument('--top', type=positive, default=40, help='Rows to list, most used in official sets first')
    d = t.add_parser('plan', help='Export a structural plan and required-joint contract')
    d.add_argument('name')
    d.add_argument('--levels', type=positive, default=2)
    d.add_argument('--colour', type=int, default=71)
    d.add_argument('--accent', type=int, default=14)
    d.add_argument('--output', required=True)
    d.add_argument('--force', action='store_true')
    d = t.add_parser('gears', help='Tooth counts, pitch radii and the centre distances at which gears mesh')
    d.add_argument('teeth', nargs='*', type=positive, help='Tooth counts to tabulate (default: the common spur and bevel sizes)')
    d = t.add_parser('trace', help='Rigid groups, turning joints and gear meshes of a plan or MPD; checks its mechanism contracts')
    d.add_argument('file', help='JSON plan or MPD/LDR')
    d.add_argument('--section', help='Read only this section and what it places')
    d = t.add_parser('check', help='Review seated joints, restraints, required mounts and assembly order')
    d.add_argument('file')
    d.add_argument('--contract')
    d.add_argument('--report')
    d.add_argument('--max-instances', type=positive, default=500)
    scope_options(d)
    c = commands.add_parser("vehicle", help="System motorcycle and boat designs, dedicated fittings, wheel packs and road, motorcycle, boat and aircraft review")
    vehicle_commands = c.add_subparsers(dest="vehicle_command", required=True)
    vehicle_commands.add_parser("list", help="List editable vehicle starting points")
    v = vehicle_commands.add_parser("wheels", help="Inspect measured, matched wheel packs")
    v.add_argument("name", nargs="?")
    v = vehicle_commands.add_parser("details", help="List or export dedicated vehicle fitting recipes")
    v.add_argument("name", nargs="?")
    v.add_argument("--palette", default="heritage-racing")
    v.add_argument("--output", help="Write an editable detail JSON plan")
    v.add_argument("--force", action="store_true")
    v = vehicle_commands.add_parser("plan", help="Export an editable vehicle plan and its design brief")
    v.add_argument("name")
    v.add_argument("--palette", help="Vehicle palette (default depends on design)")
    v.add_argument("--output", required=True)
    v.add_argument("--force", action="store_true")
    v = vehicle_commands.add_parser("check", help="Review supported vehicle interfaces in a selected family profile")
    v.add_argument("file")
    v.add_argument("--profile", choices=["road", "motorcycle", "watercraft", "aircraft"], default="road")
    v.add_argument("--recipe", choices=["touring-motorcycle", "harbour-launch"], help="Opt in to dedicated-part requirements for this exact recipe")
    v.add_argument("--ground-y", type=float, default=0)
    v.add_argument("--report")
    v.add_argument("--limit", type=positive, default=100)
    v.add_argument("--max-instances", type=positive, default=100000)
    scope_options(v)
    c = commands.add_parser("catalog", help="Search the supplied part/colour categories using descriptive symbols")
    c.add_argument("kind", choices=["categories", "parts", "colours"])
    c.add_argument("query", nargs="?", default="")
    c.add_argument("--category")
    c.add_argument("--limit", type=positive, default=12)
    c.add_argument("--max-size", type=float, nargs=3, metavar=("X","Y","Z"), help="Maximum cached full bounds in LDU; not stacking dimensions")
    c.add_argument("--include-unavailable", action="store_true", help="Include missing, alias and internal entries with status flags")
    c.add_argument("--measure", action="store_true", help="Measure selected part results and flag differences from cached dimensions")
    c = commands.add_parser("design", help="Role-based palettes and reusable architectural detail plans")
    c.add_argument("kind", choices=["palettes", "details"])
    c.add_argument("name", nargs="?")
    c.add_argument("--palette", default="botanical-bookshop")
    c.add_argument("--output", help="Write a detail JSON plan")
    c.add_argument("--force", action="store_true")
    c = commands.add_parser("part-board", help="Render 1–12 real part candidates into an offline visual shortlist")
    c.add_argument("refs", nargs='+')
    c.add_argument("--outdir", required=True)
    c.add_argument("--colour", default='19', help="Installed colour code or @colours.Name")
    c.add_argument("--timeout", type=positive, default=90)
    commands.add_parser("doctor", help="Show dependencies and source paths")
    commands.add_parser("index", help="Refresh the local parts index; source library remains unchanged")
    c = commands.add_parser("search", help="Search database part descriptions or annotated models")
    c.add_argument("kind", choices=["parts", "models", "submodels"])
    c.add_argument("query")
    c.add_argument("--limit", type=positive, default=10)
    c.add_argument("--offset", type=int, default=0, help="Result page offset")
    c.add_argument('--field', choices=['part', 'description', 'both'], default='both', help='Parts only: fields to match')
    c.add_argument('--match', choices=['terms', 'exact', 'like'], default='terms', help='Parts only: literal AND terms, equality, or SQL LIKE')
    c.add_argument('--dimensions', action='store_true', help='Parts only: include cached dimensions')
    c.add_argument('--all', action='store_true', help='Parts only: include geometry fragments, internal and renamed parts, and Duplo')
    c.add_argument('--min-size', type=float, nargs=3, metavar=('X','Y','Z'), help='Parts only: minimum cached local extents in LDU')
    c.add_argument('--max-size', type=float, nargs=3, metavar=('X','Y','Z'), help='Parts only: maximum cached local extents in LDU')
    c = commands.add_parser('dimensions', help='Look up cached dimensions for identified parts, without geometry loading')
    c.add_argument('refs', nargs='+')
    c = commands.add_parser('export-parts-descriptions', help='Create the full ignored TSV snapshot for regex search')
    c.add_argument('--force', action='store_true', help='Replace an existing description snapshot')
    c = commands.add_parser("part", help="Origin, body, studs/sockets by face and Technic ports of one or more parts")
    c.add_argument("code", nargs="+", help="Part codes; several are answered in one call")
    c.add_argument("--full", action="store_true", help="Complete metadata and every connector record")
    c.add_argument("--limit", type=positive, default=30, help="With --full: connector output limit (total is always reported)")
    c = commands.add_parser("colours", help="Look up codes in the installed LDConfig.ldr")
    c.add_argument("query", nargs="?", default="")
    c = commands.add_parser("spec", help="Search the mandatory PDF or retrieve a 1-based page")
    c.add_argument("query", nargs="?")
    c.add_argument("--page", type=positive)
    c.add_argument("--limit", type=positive, default=8)
    c = commands.add_parser("sections", help="Read original annotated model sections with source line numbers")
    c.add_argument("file")
    c.add_argument("--section")
    c = commands.add_parser("study", help="Inventory an OMR assembly hierarchy, physical BOM, and source issues")
    c.add_argument("file")
    c.add_argument("--report")
    c.add_argument("--max-instances", type=positive, default=100000)
    c.add_argument("--detail", choices=["summary", "full"], default="summary")
    c.add_argument("--limit", type=positive, default=30, help="Summary section/diagnostic rows")
    c = commands.add_parser("extract", help="Copy one dependency-closed section with namespacing and attribution manifest")
    c.add_argument("file")
    c.add_argument("--section", required=True)
    c.add_argument("--namespace", required=True)
    c.add_argument("--output", required=True)
    c.add_argument("--repair-bfc-comments", action="store_true", help="Explicitly move annotation comments before INVERTNEXT, recording each edit")
    c.add_argument("--normalize-rotations", action="store_true", help="Project nearly rigid assembly matrices (error <=0.002) to proper rotations; record changes")
    c.add_argument("--force", action="store_true")
    c = commands.add_parser("matrix", help="Compute a right-handed rotation in LDraw coordinates")
    c.add_argument("axis", choices=["x", "y", "z"])
    c.add_argument("degrees", type=float)
    commands.add_parser("profiles", help="List curated ordinary brick/plate dimensions for on placement")
    c = commands.add_parser("finalize", help="Order the building steps of a built MPD so that a person can follow them, add the licence comment and AI keywords, and check its delivery metadata")
    c.add_argument("model", help="Built MPD named after the model, ai-<model-name>.mpd (e.g. ai-ford-mustang.mpd); finalized in place unless --output is given")
    c.add_argument("--output", help="Write the finalized MPD here instead")
    c = commands.add_parser("schematics", help="Draw a design before it is built, or a built model, as schematics: x2cad scripts and PNG sheets")
    c.add_argument("source", metavar="DESIGN_OR_MODEL", help="A folder for the design of a new model, such as output/TASK/design, or a built .mpd or .ldr")
    c.add_argument("--floors", action="store_true", help="Design a building without parts, from its rooms and floor plans")
    c.add_argument("--details", action="store_true", help="Add the feature table to a design without parts and, with --floors, a sheet for floor plans and sections")
    c.add_argument("--section", dest="sections", action="append", default=[], metavar="NAME", help="Add a sheet of this submodel instead of the standard sheets; repeatable")
    c.add_argument("--outdir", help="Folder of the scripts and images (default: schematics/ beside the model)")
    c.add_argument("--timeout", type=positive, default=600, help="Seconds allowed per sheet")
    c = commands.add_parser("lint", help="Suggest fewer parts using rectangular and slope runs with seam and connection evidence")
    c.add_argument("file", help="Nova plan, MPD or LDR to inspect read-only")
    c.add_argument("--max-candidates", type=positive, help="Limit assessed proposals (default: all)")
    c.add_argument("--report", dest="lint_report", help="Also write JSON to a new file (never overwrite)")
    c = commands.add_parser("build", help="Build a validated MPD from a JSON plan")
    c.add_argument("plan")
    c.add_argument("--output", help="MPD path (default: NAME.mpd beside NAME.plan.json or NAME.json)")
    c.add_argument("--report")
    c.add_argument("--force", action="store_true", help="Replace an existing MPD after successful validation")
    c.add_argument("--no-lint", action="store_true", help="Disable design suggestions after a successful build")
    geometry_options(c, detail="summary")
    output_options(c)
    individual = {"validate": "Check an MPD's source and, with --geometry, its assembly geometry",
                  "inspect": "List placements, contacts and overlap candidates of an MPD",
                  "bom": "Physical parts list of an MPD",
                  "compare-bom": "Compare an MPD's parts list with a LeoCAD CSV",
                  "snap": "Search connector-based poses for one occurrence of an MPD",
                  "connectors": "List one occurrence's connectors in world coordinates"}
    for command in ["validate", "inspect", "bom", "compare-bom", "snap", "connectors"]:
        c = commands.add_parser(command, help=individual[command])
        c.add_argument("file")
        c.add_argument("--report")
        scope_options(c)
        if command in {"validate", "inspect"}:
            geometry_options(c, detail="summary" if command == "validate" else "full")
        if command == "validate":
            output_options(c)
        if command == "compare-bom":
            c.add_argument("--csv", required=True, help="LeoCAD-exported BOM")
        if command == "validate":
            c.add_argument("--profile", choices=["assembly", "syntax"], default="assembly")
            c.add_argument("--geometry", action="store_true")
            c.add_argument("--strict", action="store_true", help="Warnings also fail (does not extend check coverage)")
        if command == "snap":
            c.add_argument("--moving", type=int, required=True)
            c.add_argument("--fixed", type=int, help="Fixed leaf index; omitted searches other occurrences")
            c.add_argument("--limit", type=positive, default=5)
            c.add_argument("--moving-depth", type=int, help="Move this ancestor of the moving leaf: 0 is outermost placement; omitted moves the leaf")
            c.add_argument("--moving-feature", help="Stable connector ID from connectors")
            c.add_argument("--fixed-feature", help="Stable connector ID from connectors")
            c.add_argument("--max-candidates", type=positive, default=100)
            c.add_argument("--max-instances", type=positive, default=100000)
            c.add_argument("--allow-occupied", action="store_true", help="Allow deliberate reuse of occupied interfaces, e.g. sliding bars")
            c.add_argument("--output", help="Apply a candidate to a new MPD after validation")
            c.add_argument("--candidate", type=int, default=0, help="Zero-based candidate to apply")
            c.add_argument("--force", action="store_true")
        if command == "connectors":
            c.add_argument("--occurrence", type=int, required=True)
            c.add_argument("--limit", type=positive, default=50)
            c.add_argument("--offset", type=int, default=0)
            c.add_argument("--max-instances", type=positive, default=100000)
    c = commands.add_parser("cad-check", help="Run Python validation and a LeoCAD snapshot/BOM import check")
    c.add_argument("file")
    c.add_argument("--timeout", type=positive, default=90)
    scope_options(c)
    c = commands.add_parser("render", help="Render review views and export a LeoCAD BOM")
    c.add_argument("file")
    c.add_argument("--outdir", required=True)
    c.add_argument("--views", nargs="+", default=["home", "top", "front"])
    c.add_argument("--timeout", type=positive, default=90)
    scope_options(c)
    c = commands.add_parser("deliver", help="Make the files the user gets for a finished model, and print the results card to show them")
    c.add_argument("model", help="Finalized and reviewed ai-<model-name>.mpd, with metrics.md beside it")
    c.add_argument("--timeout", type=positive, default=600, help="Seconds allowed per file")
    c = commands.add_parser("instructions", help="Make the building manual of a finished model, a vector PDF of its steps; only when the user asks for it")
    c.add_argument("model", help="Finalized and reviewed ai-<model-name>.mpd")
    c.add_argument("--timeout", type=positive, default=3600, help="Seconds allowed for drawing all steps")
    c = commands.add_parser("glb", help="Convert a local model or part with semantic descriptions")
    c.add_argument("file")
    c.add_argument("--output", required=True)
    c.add_argument("--timeout", type=positive, default=180)
    # Hide specialist commands from the top-level list; they still parse and run.
    commands._choices_actions = [a for a in commands._choices_actions if a.dest not in SPECIALIST]
    return p


def mechanism_catalog_command(args, parts=None):
    from .mechanism_catalog import catalog
    target = Path(args.output) if args.output else None
    if target and target.exists() and not args.force:
        raise ValueError('Catalog output exists; use --force')
    if target and args.model and target.resolve() == Path(args.model).resolve():
        raise ValueError('Catalog output must not replace the model')
    report = catalog(parts, args.query, family=args.family, model=args.model, connectors=args.connectors)
    if target:
        atomic_write(target, dumps(report) + '\n')
    return {**report, 'parts': report['parts'][:args.limit],
            'truncated': report['selected'] > args.limit, 'output': str(target) if target else None}


def one_line_part(facts):
    """One part of several on one line: name, body, number of studs and sockets by face, Technic ports."""
    if 'error' in facts:
        return f"{facts['part']}: {facts['error']}"
    line = [f"{facts['part']} {facts['description']}"]
    if body := facts.get('body'):
        line.append(', '.join(f"{axis} {low:g}..{high:g}" for axis, low, high in zip('xyz', body['min'], body['max'])))
    for kind in ('studs', 'sockets'):
        if facts.get(kind):
            line.append(f"{kind} " + ', '.join(f'{len(at)} on {face}' for face, at in facts[kind].items()))
    line += [f'{port}: {what}' for port, what in facts.get('technic_ports', {}).items()]
    if 'moved_to' in facts:
        line.append(f"now {facts['moved_to']}")
    return ' | '.join(line)


def run(args):
    if args.command == "flex" and args.flex_command == "types":
        from .flex import definitions
        return definitions(), 0
    if args.command == 'flex' and args.flex_command == 'guide':
        from .flex_knowledge import guide
        return guide(args.type), 0
    if args.command == 'flex' and args.flex_command == 'hose':
        from .flex_authoring import Endpoint, Waypoint, document, hose
        output = Path(args.output)
        if output.exists() and not args.force:
            raise ValueError('Constraint output exists; use --force to replace it')
        source = document(hose(Endpoint(args.start, args.start_direction, args.lead, args.up),
            Endpoint(args.end, args.end_direction, args.lead, args.up),
            via=[Waypoint(v, up=args.up) for v in args.via], method=args.type,
            colour=args.colour, name=output.stem), name=output.name)
        from .flex_constraints import check_text
        report = check_text(source)
        if report['checks_passed']:
            atomic_write(output, source)
        return dict(**report, output=str(output)), 0 if report['checks_passed'] else 1
    if args.command == 'flex' and args.flex_command == 'check':
        from .flex_constraints import check
        from .flex_review import check_asset
        report = check(args.file)
        if args.asset:
            parts = get_parts(library_path(args.library), shadows=[] if args.no_shadow else args.shadow) if args.obstacles else None
            report = check_asset(args.file, args.asset, source_report=report, parts=parts, **flex_settings(args))
        elif any(v is not None for v in (args.block, args.min_radius, args.max_turn, args.tube_radius,
                                        args.min_separation, args.length, args.obstacles, args.obstacle_section)):
            raise ValueError('Geometry options require --asset; run flex build first')
        return report, 0 if report['checks_passed'] else 1
    if args.command == "knowledge":
        from .knowledge import brief, detail, search, resolve
        if args.knowledge_command == "show":
            row = resolve(args.id, family=args.family)
            return (row if args.full else detail(row)), 0
        found = search(args.query, limit=args.limit, scope=args.scope, family=args.family,
                       subject=args.subject, technique=args.technique, diversify=args.diversify)
        if args.full:
            return found, 0
        return dict(total=found['total'], engine=found['engine'], results=[brief(r) for r in found['results']],
                    next='knowledge show ID reads one result; --full lists every field'), 0
    if args.command == "examples":
        from .examples import search_examples
        from .knowledge import brief
        if args.details and args.scale:raise ValueError('--scale applies to building examples')
        found = search_examples(args.query,limit=args.limit,scale=args.scale,details=args.details,family=args.family,scope=args.scope,diversify=args.diversify)
        if args.full:
            return found, 0
        return dict(total=found['total'], results=[brief(r) for r in found['results']],
                    next='knowledge show ID reads one example; --full lists every field'), 0
    if args.command == "doctor":
        from .flex import availability
        from .mujoco_review import tool_info
        library = library_path(args.library)
        report = dict(python=sys.version.split()[0], packages={n: version(n) for n in ["pyldraw3", "numpy", "jsonschema", "ldraw-xray"]},
                      library=str(library), library_present=(library / "parts").is_dir(),
                      models=str(models_path()), database=str(database_path()), pdf=str(ROOT / "docs/ldraw-specs.pdf"),
                      shadow_sources=jsonable(shadow_paths([] if args.no_shadow else args.shadow)),
                      tools={t: tool_path(t) for t in ["leocad", "jev-rerank", "ldraw-xray", "ldraw-annotator", "lsynth", "x2cad", "mpd2glb.sh", "pdftotext"]},
                      notes=dict(leocad="user-installed renderer, found through LEOCAD, PATH or /Applications; also opens the generated models",
                                 pdftotext="optional: the specification text is committed in docs/ldraw-specs.pages.json"))
        report["synthesis"] = {"lsynth-nova": availability()}
        report["mujoco"] = tool_info()
        return report, 0 if report["library_present"] and report["mujoco"]["path"] else 2
    if args.command == "finalize":
        from .finalize import finalize
        parts = get_parts(library_path(args.library), shadows=[] if args.no_shadow else args.shadow)
        report = finalize(args.model, args.output, parts=parts)
        return report, 0 if report['checks_passed'] else 1
    if args.command == "schematics":
        from .schematics import schematics
        return schematics(args.source, library_path(args.library), outdir=args.outdir, sections=args.sections,
                          floors=args.floors, details=args.details, timeout=args.timeout)
    if args.command == "spec":
        return search_spec(args.query, args.page, args.limit), 0
    if args.command == "sections":
        return model_sections(args.file, args.section), 0
    if args.command == "matrix":
        return dict(axis=args.axis, degrees=args.degrees, matrix=jsonable(rotation(args.axis, args.degrees))), 0
    if args.command == "profiles":
        return json.loads((DATA / "rectangular-parts.json").read_text()), 0
    # Informational routes must not initialize an installed parts library.
    if args.command == 'export-parts-descriptions':
        from .part_metadata import export_descriptions
        return export_descriptions(force=args.force), 0
    if args.command == 'dimensions':
        from .part_metadata import dimension_records
        return dimension_records(args.refs), 0
    if args.command == 'search':
        if args.kind == 'parts':
            from .part_metadata import search_parts
            return search_parts(args.query, field=args.field, match=args.match, limit=args.limit,
                                offset=args.offset, dimensions=args.dimensions,
                                min_size=args.min_size, max_size=args.max_size, everything=args.all), 0
        if args.field != 'both' or args.match != 'terms' or args.dimensions or args.all or args.min_size or args.max_size:
            raise ValueError('--field, --match, --dimensions, --all and size filters apply only to search parts')
        return search_models(args.query, limit=args.limit, submodels=args.kind == "submodels", offset=args.offset), 0
    if args.command == 'catalog' and args.kind != 'colours' and not args.measure:
        from .catalog import search_catalog
        return search_catalog(None, args.kind, args.query, category=args.category, limit=args.limit,
                              include_unavailable=args.include_unavailable, max_size=args.max_size), 0
    if args.command == 'discover' and ((args.discovery_command == 'search' and args.kind == 'parts') or
                                     (args.discovery_command == 'show' and args.id.startswith('part-'))):
        from .discovery import PartDiscoveryIndex, search
        index = PartDiscoveryIndex()
        if args.discovery_command == 'show':
            row = index.get(args.id)
            return dict(row, inventory=index.inventory(row)), 0
        if args.all_families and args.construction not in {None, 'all'}:
            raise ValueError('Choose --construction or --all-families, not conflicting scopes')
        return search(index, 'parts', args.query, engine=args.engine, limit=args.limit, pool=args.pool,
                      candidates=args.candidates, system=not args.all_families, construction=args.construction,
                      min_parts=args.min_parts, max_parts=args.max_parts, max_technic_share=args.max_technic_share,
                      parent_cap=args.parent_cap, yes=args.yes, no=args.no), 0
    if args.command == 'technic' and args.technic_command == 'catalog' and not args.connectors:
        return mechanism_catalog_command(args), 0
    if args.command == 'spaceship':
        from .spaceships import design_brief, export_spaceship
        if args.spaceship_command in {'list','details'}:
            from .examples import search_examples
            return search_examples(family='spaceship', details=args.spaceship_command == 'details', limit=args.limit, diversify=args.diversify), 0
        if args.spaceship_command == 'brief':
            brief = design_brief(args.archetype)
            if args.output:
                target = Path(args.output)
                if target.exists() and not args.force:
                    raise ValueError('Output exists; use --force')
                atomic_write(target, dumps(brief)+'\n')
            return brief, 0
        return export_spaceship(args.name, args.outdir, force=args.force), 0
    library = library_path(args.library)
    parts = get_parts(library, refresh=args.command == "index", shadows=[] if args.no_shadow else args.shadow)
    if args.command == "lint":
        from .design_lint import lint
        report = lint(args.file, parts, max_candidates=args.max_candidates)
        if args.lint_report:
            with Path(args.lint_report).open("x", encoding="utf-8") as target:
                target.write(dumps(report) + "\n")
        return report, 0 if report["validation"]["checks_passed"] else 1
    if args.command == "flex":
        from .flex_workflow import build
        source = Path(args.file)
        output = args.output or (source.with_name(source.stem + '-flex.mpd') if source.suffix.lower() == '.mpd' else source.with_suffix('.mpd'))
        return build(source, output, parts, namespace=args.namespace, force=args.force,
                     timeout=args.timeout, cache=not args.no_cache, checks=flex_settings(args)), 0
    if args.command == 'review':
        return review_model(args.file, parts, library, outdir=args.outdir, force=args.force,
                            section=args.section, colour=args.colour, views=args.views,
                            renders=not args.no_render, timeout=args.timeout, draft=args.draft,
                            mujoco=args.mujoco, final=args.final, shadows=[] if args.no_shadow else args.shadow,
                            **geometry_settings(args))
    if args.command in {'manual', 'mechanism'}:
        from .manuals import prepare_manual, review_manual, export_manual
        command = getattr(args, args.command + '_command')
        if command == 'list':
            from .examples import search_examples
            return search_examples(family='mechanism', limit=100), 0
        if command == 'prepare':
            notes_path = args.notes if args.command == 'manual' else args.operation
            notes = json.loads(Path(notes_path).read_text()) if notes_path else None
            report = prepare_manual(args.file, args.section, args.outdir, parts, title=args.title,
                views=args.views, colour=args.colour, notes=notes, renders=not args.no_render,
                normalize_rotations=args.normalize_rotations, repair_bfc=args.repair_bfc_comments,
                force=args.force, max_instances=args.max_instances,
                kind='construction' if args.command == 'manual' else 'mechanism',
                overview=getattr(args, 'overview', False))
            return report, 0 if report['source_checks_passed'] and report['bom_matches'] is not False else 1
        if command == 'review':
            return review_manual(args.directory, images=args.images, note=args.note), 0
        reference = Path(args.reference)
        if not reference.is_dir():
            from .knowledge import export_directory
            reference = export_directory(args.reference, family='mechanism' if args.command == 'mechanism' else None)
        return export_manual(reference, args.outdir, force=args.force), 0
    if args.command == "discover":
        from .discovery import DiscoveryIndex, search, part_suggestions
        from .reference_catalog import prepare_reference, build_catalog, export_example, record_review
        index = DiscoveryIndex(parts)
        command = args.discovery_command
        if command == 'recipe':
            from .reference_recipes import RECIPES,recipe_plan
            if args.name is None:
                if args.output:raise ValueError('Choose a recipe name to export')
                return RECIPES,0
            plan=recipe_plan(args.name,height=args.height,colour=args.colour,accent=args.accent)
            _,_,diagnostics=build_plan(plan,parts)
            if any(d['severity']=='error' for d in diagnostics):return dict(written=False,diagnostics=diagnostics),1
            if args.output:
                target=Path(args.output)
                if target.exists() and not args.force:raise ValueError('Output exists; use --force')
                atomic_write(target,dumps(plan)+'\n')
            return dict(plan=plan,output=args.output,recipe=RECIPES[args.name],next='Build, inspect connections, render and review the adapted module.'),0
        if command == 'index':
            return index.ensure(force=args.refresh),0
        if command == 'parts':
            return part_suggestions(json.loads(Path(args.results).read_text())['results'],limit=args.limit),0
        if command == 'search':
            if args.all_families and args.construction not in {None, 'all'}:
                raise ValueError('Choose --construction or --all-families, not conflicting scopes')
            return search(index,args.kind,args.query,engine=args.engine,limit=args.limit,pool=args.pool,candidates=args.candidates,
                          system=not args.all_families,construction=args.construction,min_parts=args.min_parts,max_parts=args.max_parts,
                          max_technic_share=args.max_technic_share,parent_cap=args.parent_cap,yes=args.yes,no=args.no),0
        index.ensure()
        if command == 'show':
            row=index.get(args.id)
            return dict(row,inventory=index.inventory(row)),0
        if command == 'prepare':
            return prepare_reference(index,index.get(args.id),args.outdir,views=args.views,colour=args.colour,contacts=args.contacts,refresh=args.refresh),0
        if command == 'catalog':
            manifest=json.loads(Path(args.manifest).read_text())
            if 'references' not in manifest and 'results' in manifest:
                manifest=dict(title=manifest.get('query','Discovery shortlist'),references=[dict(id=r['id'],role=manifest.get('query','reference')) for r in manifest['results']])
            report=build_catalog(index,manifest,args.outdir,views=args.views,contacts=args.contacts,refresh=args.refresh,
                                 jobs=args.jobs,
                                 progress=lambda value:print(json.dumps(value),file=sys.stderr,flush=True))
            return report,1 if report['failures'] else 0
        if command == 'review':
            return record_review(index,args.id,args.catalog,decision=args.decision,note=args.note,viewed_views=args.viewed_views),0
        if command == 'example':
            return export_example(index,args.id,args.catalog,args.output,title=args.title,lesson=args.lesson,
                                  placement_notes=args.placement_notes,scale=args.scale,force=args.force),0
    if args.command == 'technic':
        if args.technic_command == 'catalog':
            return mechanism_catalog_command(args, parts), 0
        from .technic import parts_report
        from .technic_recipes import RECIPES, structure_plan
        from .technic_review import review_structure
        if args.technic_command == 'list':
            return RECIPES, 0
        if args.technic_command == 'gears':
            from .mechanism import gear_guide
            return gear_guide(args.teeth), 0
        if args.technic_command == 'trace':
            from .mechanism import trace
            report = trace(args.file, parts, section=args.section)
            return report, 0 if report['checks_passed'] else 1
        if args.technic_command == 'parts':
            report = parts_report(parts, args.code, role=args.role, query=args.query, top=args.top)
            return report, 0 if all(not isinstance(p, dict) or p.get('geometry_matches', True) for p in report['parts']) else 1
        if args.technic_command == 'plan':
            target = Path(args.output)
            contract_path = target.with_suffix('.structure.json')
            if not args.force and (target.exists() or contract_path.exists()):
                raise ValueError('Output or structure contract exists; use --force')
            plan, contract = structure_plan(args.name, levels=args.levels, colour=args.colour, accent=args.accent)
            _, model, diagnostics = build_plan(plan, parts)
            review = review_structure(model, parts, contract=contract)
            diagnostics.extend(analyze_geometry(model, parts, detail='summary')['diagnostics'])
            if any(d['severity']=='error' for d in diagnostics) or not review['checks_passed']:
                return dict(written=False, diagnostics=diagnostics, structure=review), 1
            import hashlib
            contract['model_sha256'] = hashlib.sha256(model.to_ldraw().encode()).hexdigest()
            plan['sections'][0]['structure'] = contract_path.name
            atomic_write(target, dumps(plan)+'\n')
            atomic_write(contract_path, dumps(contract)+'\n')
            return dict(plan=str(target), contract=str(contract_path), scope='technic-structure',
                        next=f'Review with: ldraw-agent review {target}; open the previews and inspect insertion access.'), 0
        source, _ = selected_source(args.file, args.section, args.colour)
        model, diagnostics = validate_text(source, parts, assembly=True, instance_limit=args.max_instances)
        contract = json.loads(Path(args.contract).read_text()) if args.contract else None
        review = review_structure(model, parts, contract=contract, instance_limit=args.max_instances)
        review['source_diagnostics'] = diagnostics
        review['checks_passed'] &= not any(d['severity']=='error' for d in diagnostics)
        if args.report:
            atomic_write(Path(args.report), dumps(review)+'\n')
        return review, 0 if review['checks_passed'] else 1
    if args.command == "vehicle":
        from .vehicles import DESIGNS, vehicle_plan, wheel_report, design_brief
        if args.vehicle_command == "list":
            return DESIGNS, 0
        if args.vehicle_command == "wheels":
            return wheel_report(parts, args.name), 0
        if args.vehicle_command == "details":
            from .vehicle_details import DETAILS, detail_plan
            if not args.name:
                if args.output:raise ValueError('Choose a vehicle detail name to export')
                return DETAILS, 0
            plan = detail_plan(args.name, args.palette)
            _, _, diagnostics = build_plan(plan, parts)
            if any(d['severity']=='error' for d in diagnostics):
                return dict(checks_passed=False, written=False, diagnostics=diagnostics), 1
            if args.output:
                target = Path(args.output)
                if target.suffix.casefold() != '.json':raise ValueError('Plan output must end in .json')
                if target.exists() and not args.force:raise ValueError('Detail plan exists; use --force')
                atomic_write(target, dumps(plan)+'\n')
            return dict(recipe=DETAILS[args.name], plan=plan, output=args.output, diagnostics=diagnostics), 0
        if args.vehicle_command == "plan":
            target = Path(args.output)
            if target.suffix.casefold() != '.json':
                raise ValueError('Plan output must end in .json')
            brief = target.with_name(target.stem+'.brief.json')
            if not args.force and (target.exists() or brief.exists()):
                raise ValueError('Plan/brief exists; use --force')
            plan = vehicle_plan(args.name, args.palette)
            # Resolve and validate before exporting; standard build still does
            # the full geometry/contact pass on the saved editable plan.
            _, _, diagnostics = build_plan(plan, parts)
            if any(d['severity']=='error' for d in diagnostics):
                return dict(checks_passed=False, written=False, diagnostics=diagnostics), 1
            atomic_write(target, dumps(plan)+'\n')
            atomic_write(brief, dumps(design_brief(args.name, args.palette))+'\n')
            return dict(plan=str(target), brief=str(brief), diagnostics=diagnostics,
                        next='Build, validate, vehicle check, render and open all review views.'), 0
        from .vehicle_review import review_vehicle
        model, diagnostics = validate_file(args.file, parts, assembly=True, section=args.section,
                                           colour=args.colour, instance_limit=args.max_instances)
        if model is None or any(d['severity']=='error' for d in diagnostics):
            return dict(checks_passed=False, diagnostics=diagnostics), 1
        report = review_vehicle(model, parts, profile=args.profile, recipe=args.recipe, ground_y=args.ground_y, limit=args.limit,
                                instance_limit=args.max_instances)
        report['diagnostics'] = diagnostics+report['diagnostics']
        report.update(file=args.file, section=args.section)
        return report, 0 if report['checks_passed'] else 1
    if args.command == "part-board":
        from .boards import part_board
        return part_board(args.refs,parts,library,args.outdir,colour=args.colour,timeout=args.timeout), 0
    if args.command == "catalog":
        from .catalog import search_catalog
        return search_catalog(parts,args.kind,args.query,category=args.category,limit=args.limit,
                              include_unavailable=args.include_unavailable,max_size=args.max_size,measure=args.measure), 0
    if args.command == "design":
        from .details import RECIPES, detail_plan, palette_report
        if args.kind == 'palettes':
            if args.output:raise ValueError('--output is for detail plans')
            return palette_report(parts,args.name), 0
        if not args.name:
            if args.output:raise ValueError('Choose a detail name to export')
            return RECIPES, 0
        plan=detail_plan(args.name,args.palette)
        if args.output:
            if Path(args.output).exists() and not args.force:raise ValueError('Output exists; use --force')
            atomic_write(args.output,dumps(plan)+'\n')
        return dict(plan=plan,output=args.output,review='Build, inspect and render this detail before placing it; reserve its envelope at the interface.'), 0
    if args.command == "study":
        # An informational inventory is useful even when the reference has errors.
        report=study_model(args.file, parts, instance_limit=args.max_instances)
        report["detail"]=args.detail
        if args.detail=="summary":
            report.pop("bom")
            report["sections_truncated"]=len(report["sections"])>args.limit
            report["sections"]=[{k:v for k,v in s.items() if k in {"name","kind","direct_placements","physical_placements","scene_instances","reachable","steps"}}
                                for s in report["sections"][:args.limit]]
            report["diagnostics_truncated"]=len(report["diagnostics"])>args.limit
            report["diagnostics"]=report["diagnostics"][:args.limit]
        return report, 0
    if args.command == "extract":
        target = Path(args.output)
        manifest_path = target.with_suffix(".manifest.json")
        if target.suffix.casefold() != ".mpd":
            raise ValueError("Output must end in .mpd")
        if target.resolve() == Path(args.file).resolve():
            raise ValueError("Extraction must not overwrite the source")
        if (target.exists() or manifest_path.exists()) and not args.force:
            raise ValueError("Output/manifest exists; use --force")
        text, manifest = extract_section(args.file,args.section,namespace=args.namespace,
                                        repair_bfc=args.repair_bfc_comments, normalize_rotations=args.normalize_rotations)
        _, diagnostics = validate_text(text, parts, assembly=False)
        manifest.update(syntax_checks_passed=not any(d["severity"] == "error" for d in diagnostics), diagnostics=diagnostics)
        # Extraction intentionally retains invalid source for review; never claims a validated build.
        atomic_write(target,text)
        atomic_write(manifest_path,dumps(manifest)+"\n")
        return dict(output=str(target),manifest=str(manifest_path),root=manifest["root"],
                    written=True,checks_passed=manifest["syntax_checks_passed"],diagnostics=diagnostics,
                    changes=len(manifest["changes"])), 0 if manifest["syntax_checks_passed"] else 1
    if args.command == "render":
        from ldraw import inspect_model
        from ldraw.lines import Line, OptionalLine, Triangle, Quadrilateral
        model, diagnostics = validate_file(args.file, parts, assembly=False, section=args.section, colour=args.colour)
        bounds = None
        if model and not any(d["severity"] == "error" for d in diagnostics):
            model, render_parts = physical_context(model, parts)
            raw_geometry = any(isinstance(obj, (Line, OptionalLine, Triangle, Quadrilateral))
                               for m in [model, *model.submodels.values()] for obj in m.objects)
            if not raw_geometry:
                inspection = inspect_model(model, render_parts)
                if inspection.complete:
                    bounds = inspection.bounds
        with TemporaryDirectory(prefix="ldraw-section-") as tmp:
            source = args.file
            if args.section:
                text, _ = selected_source(args.file,args.section,args.colour)
                source = Path(tmp)/"section.mpd"
                atomic_write(source,text)
            report = render(source, library, args.outdir, views=args.views, timeout=args.timeout, bounds=bounds)
        report.update(source=args.file, section=args.section, source_diagnostics=diagnostics)
        return report, 0
    if args.command == "cad-check":
        model, diagnostics = validate_file(args.file, parts, assembly=Path(args.file).suffix.casefold() == ".mpd", section=args.section, colour=args.colour)
        if model and not any(d["severity"] == "error" for d in diagnostics):
            with TemporaryDirectory(prefix="ldraw-section-") as tmp:
                source = args.file
                if args.section:
                    text,_ = selected_source(args.file,args.section,args.colour)
                    source = Path(tmp)/"section.mpd"
                    atomic_write(source,text)
                report = cad_check(source, library, timeout=args.timeout)
            return dict(checks_passed=True, diagnostics=diagnostics, cad=report), 0
        return dict(checks_passed=False, diagnostics=diagnostics, cad=None), 1
    if args.command == "deliver":
        from .deliver import deliver
        return deliver(args.model, library, parts, timeout=args.timeout)
    if args.command == "instructions":
        from .instructions import instructions
        return instructions(args.model, library, parts, timeout=args.timeout)
    if args.command == "glb":
        return prepare_glb(args.file, library, args.output, parts, timeout=args.timeout), 0
    if args.command == "index":
        return dict(parts=len(parts.by_code), library=str(library), index=str(parts.path)), 0
    if args.command == "colours":
        from .catalog import find_colours
        return find_colours(args.query, parts), 0
    if args.command == "part" and len(args.code) > 1:
        if args.full:
            raise ValueError('--full describes one part; ask for several without it')
        rows, status = [], 0
        for one in args.code:
            try:
                result, code_status = run(argparse.Namespace(**{**vars(args), 'code': [one]}))
            except (ValueError, PartError) as exc:
                result, code_status = dict(part=one, error=str(exc)), 1
            rows.append(one_line_part(result))
            status = max(status, code_status)
        return dict(parts=rows, note='Local LDU, -Y up; x, y and z give the body without studs. '
                                     'Ask for one part to see where each stud and socket is.'), status
    if args.command == "part":
        from .catalog import resolve_part
        args.code = args.code[0]
        code = (resolve_part(args.code,parts) if args.code.startswith('@') else args.code).casefold().removesuffix(".dat")
        part = parts.part(code=code)
        if not args.full:
            from .placement import facts
            from .flex_plan import ports
            result = facts(parts, code)
            if replacement := moved_to(part):
                result['moved_to'] = replacement
            result['on_profile'] = code in profiles()
            try:
                found = ports(parts, code)
                if found:
                    result['flex_ports'] = found
            except ValueError:
                pass
            if 'technic_ports' in result:
                from .technic import canonical, registry
                entry = registry()['parts'].get(canonical(code), {})
                result['role'] = entry.get('role')
                if entry.get('nozzles'):
                    result['hose_nozzles'] = {n['id']: f"at {n['at']} outward {n['outward']}" for n in entry['nozzles']}
                result['note'] = ('Local LDU, -Y up. Technic seats name these ports: on: {to, hole, pin} or '
                                  'join: {to, holes, side}. --full: every connector.')
            else:
                result['note'] = 'Local LDU, -Y up. on: {to, face, stud, socket} counts in this order. --full: every connector.'
            from .knowledge import techniques_by_part
            if using := techniques_by_part().get(result.get('moved_to', code).removesuffix('.dat')):
                result['techniques'] = dict(total=len(using), first=using[:5], next='knowledge show ID')
            return result, 0
        g = parts.geometry(code)
        from .flex_plan import ports
        try:
            flex_ports = dict(geometry_matches=True, ports=ports(parts, code))
        except ValueError as exc:
            flex_ports = dict(geometry_matches=False, ports={}, note=str(exc))
        return dict(code=code + ".dat", path=str(part.path.resolve()), metadata=jsonable(part.metadata),
                    complete=g.complete, bounds=jsonable(g.bounds), size=jsonable(g.bounds.size) if g.bounds else None,
                    stud_positions=[jsonable(s.position) for s in g.top_studs],
                    connector_count=len(g.connections), connectors=jsonable(g.connections[:args.limit]),
                    connectors_truncated=len(g.connections) > args.limit, diagnostics=jsonable(g.diagnostics),
                    connection_metadata=metadata_summary(g.connection_metadata),
                    rectangular_profile=profiles().get(code),
                    flex_ports=flex_ports,
                    note="All coordinates are local LDU. Connector inference is evidence; inspect uncertain fits."), 0 if g.complete else 1
    if args.command == "build":
        target = Path(args.output) if args.output else Path(args.plan).with_name(model_name(args.plan) + '.mpd')
        if target.suffix.casefold() != ".mpd":
            raise ValueError("Output must end in .mpd")
        if target.exists() and not args.force:
            raise ValueError("Output exists; use --force to replace after successful validation")
        plan = load_plan(args.plan)
        snapshots = []
        text, model, report = build_checked(plan, parts, on_connectivity=None if args.no_lint else snapshots.append,
                                            **geometry_settings(args))
        report.update(profile="assembly", output=str(target), written=report['checks_passed'])
        if report['written']:
            atomic_write(target, text)
            if not args.no_lint:
                # Advisory failures must never change the validated output or its exit status.
                try:
                    from .design_lint import lint_checked
                    report['lint'] = lint_checked(args.plan, model, parts, plan, report,
                                                  snapshots[0] if snapshots else None, match_contacts=args.contacts != 'none')
                except Exception as exc:
                    report['lint'] = dict(coverage=dict(status='unavailable'), error=f'{type(exc).__name__}: {exc}')
        elif text:
            # Never replace the delivered MPD with a failing build; keep a draft to render and inspect.
            draft = target.with_name(target.stem + '.draft.mpd')
            atomic_write(draft, text)
            report['draft'] = str(draft)
        return report, 0 if report['checks_passed'] else 1
    assembly = args.command == "validate" and args.profile == "assembly"
    model, diagnostics = validate_file(args.file, parts, assembly=assembly, section=args.section, colour=args.colour,
                                       instance_limit=getattr(args,"max_instances",100000))
    report = dict(file=args.file, section=args.section, profile="assembly" if assembly else "syntax", checks_passed=False,
                  physical_validity="not_proven", diagnostics=diagnostics)
    if model and not any(d["severity"] == "error" for d in diagnostics):
        if args.command == "bom":
            model, parts = physical_context(model, parts)
            report["bom"] = jsonable(model.bill_of_materials(parts=parts))
            report["physical_placements"] = sum(row["quantity"] for row in report["bom"])
        elif args.command == "compare-bom":
            report["comparison"] = compare_bom(model,parts,args.csv)
            report["checks_passed"] = report["comparison"]["matches"]
            return report, 0 if report["checks_passed"] else 1
        elif args.command == "snap":
            result = snap_report(model, parts, args.moving, args.fixed, limit=args.limit,
                moving_depth=args.moving_depth, moving_feature=args.moving_feature, fixed_feature=args.fixed_feature,
                max_candidates=args.max_candidates, instance_limit=args.max_instances, allow_occupied=args.allow_occupied)
            report.update(result)
            if args.output:
                from .builder import serialize_mpd
                target = Path(args.output)
                if target.resolve() == Path(args.file).resolve():
                    raise ValueError('Snap output must differ from the source file')
                if target.suffix.casefold() != '.mpd':
                    raise ValueError('Snap output must end in .mpd')
                if target.exists() and not args.force:
                    raise ValueError('Output exists; use --force')
                updated = apply_snap(model, result, args.candidate)
                text = serialize_mpd(updated)
                parsed, checked = validate_text(text, parts, assembly=True, instance_limit=args.max_instances)
                diagnostics.extend(checked)
                if not any(d['severity']=='error' for d in diagnostics):
                    geometry = analyze_geometry(parsed, parts, detail='summary', instance_limit=args.max_instances)
                    report['geometry'] = geometry
                    diagnostics.extend(geometry['diagnostics'])
                report.update(output=str(target), written=not any(d['severity']=='error' for d in diagnostics))
                if report['written']:
                    atomic_write(target, text)
            elif not result['candidates']:
                report.update(checks_passed=False, reason='No eligible verified snap candidates; inspect connector coverage, occupancy, and search limits')
                return report, 1
        elif args.command == "connectors":
            report['connections'] = connection_report(model, parts, args.occurrence, limit=args.limit,
                offset=args.offset, instance_limit=args.max_instances)
            if not report['connections']['complete']:
                report.update(checks_passed=False)
                return report, 1
        elif args.command == "inspect" or (args.command == "validate" and args.geometry):
            report.update(check_model(model, parts, diagnostics, **geometry_settings(args)))
            diagnostics = report['diagnostics']
        report["checks_passed"] = not any(d["severity"] == "error" for d in diagnostics)
    failed = not report["checks_passed"] or (getattr(args, "strict", False) and bool(diagnostics))
    return report, 1 if failed else 0


SUMMARIZED = {"build", "review", "validate"}


def main():
    from . import telemetry
    from .report import one_line, schema_diagnostic, summarize, text
    start = telemetry.started()
    args = parser().parse_args()
    try:
        report, status = run(args)
    except jsonschema.ValidationError as exc:
        diagnostic = schema_diagnostic(exc, getattr(exc, "nova_file", None))
        report, status = dict(checks_passed=False, error=diagnostic["message"], error_type=type(exc).__name__,
                              failed_stage="schema", diagnostics=[diagnostic]), 2
    except (OSError, ValueError, PartError, RecursionError, sqlite3.Error, subprocess.SubprocessError) as exc:
        report, status = dict(checks_passed=False, error=str(exc), error_type=type(exc).__name__), 2
        from .identity import BuildError
        if isinstance(exc, BuildError):
            report.update(failed_stage=exc.stage, diagnostics=exc.diagnostics)
    report = jsonable(report)
    if getattr(args, "report", None):
        atomic_write(args.report, text(report) + "\n")
    shown = report
    if (args.command in SUMMARIZED and isinstance(report, dict) and not getattr(args, "full", False)
            and getattr(args, "detail", "summary") != "full"):
        shown = one_line(report) if getattr(args, "quiet", False) else summarize(report)
    if args.command == 'build' and args.quiet and shown is not report:
        output = json.dumps(shown, ensure_ascii=False, allow_nan=False) + "\n"
    elif args.command in ('deliver', 'instructions') and 'card' in report:
        output = report['card'] + "\n"
        for problem in report['problems']:
            print(f'Tell the user, above the card: {problem}', file=sys.stderr)
    else:
        output = text(shown) + "\n"
    print(output, end="")
    # Lint accepts multi-file inputs. A user-configured append-only trace could alias one of them.
    if args.command != "lint":
        telemetry.record(sys.argv[1:], start, stdout_bytes=len(output.encode()), status=status,
                         error_type=report.get("error_type") if isinstance(report, dict) else None)
    return status


if __name__ == "__main__":
    sys.exit(main())
