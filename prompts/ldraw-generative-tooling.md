# Goal: Create Tooling and Resources for Generative LDraw Modelling

From the **LDraw language specification**, located at `docs/ldraw-specs.pdf`, create the required python tooling and resources like e.g. **agentic** reference docs, required for an agent to **generate geometrically, sintactically and semantically correct LDraw models**, expressed as `.mpd` source files.

Maintain the root [AGENTS.md](../AGENTS.md) as the concise entry point for agents,
including lower-capability ones, to generate **new LDraw models** with the tooling
and reference docs. Put detailed, task-specific guidance in `docs/agent/` and link
it from that entry point. `instructions.md` is a compatibility pointer only.

## Construction and part-information policy

Start with documented construction principles, curated lessons, recipes and
examples, then adapt them to the brief. Part retrieval answers specific questions
within that workflow; it must not become piece-by-piece design or reinvention of
existing construction tools. Never directly read, search or independently parse
library `.dat` files for information. Use the [part-information guide](../docs/agent/guides/part-information.md)
to choose SQL, FTS/BM25, Jev, regex over the ignored TSV, categories or cached
dimensions. Obtain exact filenames before targeted rendering or tool inspection.
Use established retrieval techniques and compact results rather than ad-hoc
parsers or new search engines. Missing metadata is not permission to scan `.dat`.

For original spacecraft, establish silhouette and scale before choosing a source.
Compare suitable construction lessons from at least three source models when
available, recording a smaller pool when necessary. Use the
[spacecraft comparison workflow](../docs/agent/guides/design-models.md#compare-construction-sources-before-selecting-one)
and source-diverse searches to choose principles for particular roles. SNOT is
the construction default; no example supplies a default spacecraft shape.

## Resources

- `./docs/ldraw-specs.pdf` (MANDATORY): the **full LDraw language specification**.
- `data/models-annotated/`: annotated Official Model Repository (OMR) models, in `.mpd` format.
- `data/ldraw-info.db`: searchable part, model and submodel descriptions.
- `data/parts-descriptions-full.tsv`: full ignored description snapshot for regex searches; create with `./ldraw-agent export-parts-descriptions`.
- `data/categories/`: dimension estimates and descriptive symbols; minifigure groups are useful and general classifications are fallible.
- `data/offLibShadow/`: connector metadata.
- `LDRAW_DIR`, falling back to `LDRAWDIR` when unset or empty: official LDraw parts library; `.dat` parts are under its `parts/` directory.

## Tooling

You are free to **install** any required **python packages** and **extra tooling** in order to fulfill this task: **DO NOT** reinvent the wheel!

Currently available tooling:

- `leocad`: a CLI tool for several operations to be performed on a model or part, like e.g. get its BOM or render an image for the model. Run `leocad --help` for options.
    * `leocad -l "${LDRAW_DIR:-$LDRAWDIR}" -csv parts-bom.csv <model-or-part.ext>`: provides a parts BOM for the given model or part.
    * `leocad -l "${LDRAW_DIR:-$LDRAWDIR}" -i rendered-model.png --viewpoint home <model-or-part.ext>`: renders the given viewpoint for the model or part.
    * Use the other options at your discretion.
- `jev-rerank`: project-local semantic search CLI (`bin/jev-rerank`, installed by `./setup.sh`). Query `data/ldraw-info.db`; check service availability and use the [FTS fallback](../docs/agent/reference/cli.md#check-jev-availability-before-searching) when unavailable.
- `scripts/mpd2glb.sh`: project-local semantic GLB converter (`bin/bun` and `bin/mpd2glb.mjs`, installed by `./setup.sh`). The repository's `./prepare-glb.sh` wraps it to export `.mpd`, `.dat` or `.ldr` sources with part descriptions.
- `bin/ldraw-xray render MODEL --section NAME --steps N,M-K --view home --view front`: project-local step renderer (needs LeoCAD). Use consecutive images from different views to study reference constructions, inspect unfinished submodels, detect defects and improve their design. See the [build-page workflow](../docs/agent/guides/review-models.md).
- `lsynth-nova`: Python synthesis engine installed by `./setup.sh`, with its standalone CLI at `bin/lsynth`. Use `./ldraw-agent flex types` and `flex build SOURCE.ldr --output output/asset.mpd` for flexible parts that integrate with normal plans and review. See [flexible parts](../docs/agent/reference/flex.md); preserve constraints and synthesis manifests.
