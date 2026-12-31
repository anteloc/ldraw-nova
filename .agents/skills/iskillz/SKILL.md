---
name: iskillz
license: AGPL-3.0
description: >
  Creates, reviews and maintains Agent Skills. Builds independently installable
  skills from documentation sites, Git repositories or local folders, letting
  the user choose and refine each skill's coverage, then generates and validates
  SKILL.md files, task guides and linked source documents. Also turns recurring
  workflows into hand-written skills. Use when asked to create skills from API,
  SDK or library docs, package or install a skill, learn a large unfamiliar API
  for a project that lacks a suitable skill, turn a repeated task into a skill,
  write or refactor SKILL.md, fix frontmatter or reference paths, bundle skill
  scripts, debug missed or unwanted triggers, or compare a skill revision
  against earlier outputs.
---

# Build, write and maintain Agent Skills

An agent sees a skill's **name and description** when choosing a skill. It
reads **SKILL.md** once it chooses, then opens **resources** as needed. Put
the reason to activate in the description, the default procedure in the body
and specialized details behind direct links.

| Request | Follow |
| --- | --- |
| Make skills from API, SDK or library docs | [Build from documentation](#build-from-documentation) |
| Turn a recurring task or workflow into a skill | [Write a skill by hand](#write-a-skill-by-hand) |
| Fix, review, refactor, test or refresh a skill | [Maintain and verify](#maintain-and-verify) |

Run the `iskillz` command from the project root. Prefix it with `uv run` in
a project that uses uv. If the command is missing, ask the user to install
the `iskillz` package. All commands support `--json`.

## Build from documentation

Build one skill per subject the user selects. Each skill works on its own.

1. Check for an existing skill first. If you identified a need for a new
   skill yourself, ask before starting. Choose the documentation version
   matching the project. Prefer a published site for generated Sphinx APIs.
2. Run `build` in a fresh temporary workspace outside the project. Supply
   one or more sources in a stable order. Add `--project DIR` or
   `--to SKILLS_DIR` when installation is requested.
3. **Show the subject catalog and collect the user's choices before planning.**
   Explain what each proposed skill would cover. Identify the source when
   titles repeat. Include standalone pages separately. Ask which subjects to
   build and what to include, exclude, split, merge or rename in each.
   Honor choices already given. Never default to building every subject.
4. Save the choices using `select` below. Repeat the same `build` command.
   For each `pending` prompt, read it and write the requested answer to the
   path at its end. Repeat until all selected skills pass validation. You do
   the planning and writing. Do not pass `--agent` yourself.
5. Inspect each skill against the user's scope, especially exclusions, the
   activation description, unresolved links and size warnings. Report the
   resulting skill paths and any installation destinations. Agents may need
   a new session to discover installed skills. To use one immediately, read
   its `SKILL.md` and follow the relevant link.

```bash
iskillz build SOURCE_1 SOURCE_2 -o work
iskillz subjects -o work
iskillz select 1 3 -o work
iskillz build SOURCE_1 SOURCE_2 -o work
```

## Refine each selection

For custom choices write a selection file and run
`select --file choices.json -o work` instead of selecting by number.
Use subject IDs and document paths from `work/subjects.json`. Preserve the
user's exact instructions. Use separate entries to split a subject and
multiple subject IDs in one entry to merge. Give each skill a distinct name.

For example, the user selects API Reference and excludes C functions and
memory ownership. Keep the classes and options catalogs and only the
constants and data structures sections from the C API page.

```json
{
  "skills": [{
    "name": "moonshine-api-reference",
    "subjects": ["source-1:api-reference"],
    "instructions": "Exclude C functions and memory ownership.",
    "include": ["Classes", "Options", "Constants", "Data structures"],
    "exclude": ["C functions", "Memory ownership"],
    "documents": {
      "source-1/api/classes.md": [],
      "source-1/api/options.md": [],
      "source-1/api/c-api.md": ["c-api/constants", "c-api/data-structures"]
    }
  }]
}
```

- `documents` lists permitted primary pages. An empty array keeps the whole
  page. Section IDs keep a heading and its descendants, including any
  language tabs. Select only the relevant subtrees of mixed documents.
  Incidental mentions in retained passages are fine. Omit dedicated
  coverage of excluded material throughout the skill.
- If you leave out `documents`, plain selections use the subject's pages.
  Refinements in prose produce a scope-resolution prompt before planning.
  Ask the user only if their constraints conflict or are ambiguous.
- Add optional `support` using the same mapping for necessary pages outside
  the subject. Consider installation, licensing or comparisons that inform
  a decision. Keep support within scope. Set `package_version` only when
  verified against the package source.
- `build --selection choices.json` accepts an explicit selection in advance.
  Even a command-line `--agent "COMMAND"` build waits for user selection
  when none is supplied. The external command reads prompts on stdin and
  returns answers on stdout.

## Workspace and retries

| Command | Behavior |
| --- | --- |
| `fetch SOURCE` | Read Markdown or other text URLs directly. Convert HTML and local reStructuredText with bundled pandoc. |
| `map ROOT.md` | Read navigation or crawl Markdown links. Save taxonomy JSON and Mermaid. |
| `subjects` | Redisplay the numbered catalog from `build`. |
| `select IDS...` | Save the selection for the next build. |
| `plan` | Write a prompt for grouping the selected docs into tasks. The prompt holds the planning rules. |
| `generate` | Write prompts for the root and necessary guides. Each prompt holds the writing rules. |
| `check DIR` | Validate metadata, size, one-hop navigation, paths and source links. |
| `package DIR` | Check and zip one skill with its top-level folder. |
| `install DIR_OR_ZIP` | Copy one skill to `--to` or `--project`. Existing installs require `--force`. |

`build` accepts local files or folders, Git repositories, GitHub/GitLab
tree or blob URLs, HTML sites and direct text URLs. Markdown and explicit
`llms.txt` indexes follow same-host links breadth-first, trying `.md` for
extensionless links. The crawl stays under the index's matching directory
when linked (for example `cookbooks.md` → `cookbooks/`), otherwise under its
parent directory. Use `--max-pages 1` for a single page. Other plain text
URLs supply one document. Use `--ref` and `--path` for Git,
`--max-pages` for sites (default 500), `--refresh` to refetch remote sources,
and `--base-url` for a local docs directory's upstream URL. Source flags
apply to all sources. Prefer versioned URLs for different releases.

Each source has a taxonomy under `work/sources/source-N/`. Show the user
`subjects.md` and the relevant `plan.md` diagrams. Each skill's plan,
prompts and answers live under `work/builds/NAME/`. Edit `answers/plan.json`
and the Markdown answers there for lasting corrections. Changed scopes or
inputs archive stale answers under `previous/`. Rebuild only with the same
sources in the same order. Keep the workspace until outputs are saved.

`generate -o work/builds/NAME --only TOPIC` requests a fresh guide. Use the
skill name for the root. `--redo` re-requests all answers for the command.
Standalone `fetch`, `map`, `plan` and `generate` also support the original
single-skill workspace format. Direct generation reads `plan.json`.

Outputs under `work/skills/NAME/` are rebuilt from scratch. Source-free
groups are headings. Short pages and catalogs usually open directly.
`references/docs/` keeps source text with repaired destinations, labeled
excerpts and numbered contents for long pages. The root links every file.
For unresolved source links, supply an upstream URL or include the missing
document when appropriate. Fix broken generated navigation before packaging.

`--project` installs into each existing agent directory in the project
(`.agents`, `.claude`, `.codex`, `.gemini`, `.opencode`, `.qwen`).
If none exists, use `--to DIR/.agents/skills` or the agent's equivalent.

## Write a skill by hand

Start with one real request, the inputs available to the agent and a result
you can verify.

1. Check for an existing skill covering the same outcome. Pick one task
   and identify a similar request that should go elsewhere.
2. Choose where the source lives. Follow the project's existing layout and
   keep a single editable copy. For example, a project may keep sources in
   `skills/<name>/` and link `.agents/skills/<name>` and
   `.claude/skills/<name>` to `../../skills/<name>`. Check for conflicts
   before adding a link. Leave unrelated installations alone.
3. Write the smallest complete procedure in one file. Include how to find
   inputs, what to do when an assumption fails and how to verify the result.
   Split out details when a task can skip them. Provide each path relative
   to the skill root and say when to open it.
4. Try it on an example. Move any correction that another agent would need
   into the step where it matters.

Here is a complete example for `skills/skill-inventory/SKILL.md`.

```markdown
---
name: skill-inventory
description: Lists project skills and their purposes. Use when asked for a catalog of skills maintained in this repository.
---

# List project skills

Read the frontmatter of each `skills/*/SKILL.md` from the repository root.
Return a table sorted by name with the description and source path.
Report any missing name or description alongside its file path.
Check that each source appears once, including any reported errors.
```

With a single source and two discovery links, expect one row. A request
to edit a skill description should go to the authoring workflow.

## Maintain and verify

- Inspect the target and its discovery paths first. Follow symlinks to the
  source. Reproduce the reported problem before editing and save a
  known-good case. If the skill is missing from the catalog, inspect the
  path and YAML. If it appears but activates incorrectly, test the
  description. If it loads and fails, trace the first wrong step in the
  procedure or script.
- To refresh a skill built from documentation, build in a fresh workspace
  and compare with the installed version before replacing it. Generation
  replaces the output directory, so preserve project-specific instructions
  and tests.
- Make the smallest change that addresses the cause. If you move a file,
  update its callers, the root index and examples in the same change.
- Run the check on the skill's directory. Fix reported problems and rerun.

```bash
iskillz check skills/skill-inventory
```

- In a fresh session, confirm discovery, try the intended request and a
  close miss without naming the skill, and inspect the resulting work. For
  a revision, replay the original failure and the known-good case. Report
  which checks ran, evidence of the outcome and anything still untested.

## Guides

Open the guide that fits the current task. Consult its source for more detail.

| Task | Guide | Source |
| --- | --- | --- |
| Turn a worked example into a reusable procedure | [Authoring](references/authoring.md) | [Best practices](references/docs/skill-creation-best-practices.md) |
| Fix frontmatter, layout or broken references | [Validation](references/validation.md) | [Specification](references/docs/specification.md) |
| Test missed or unwanted activations | [Triggers](references/triggers.md) | [Optimizing descriptions](references/docs/skill-creation-optimizing-descriptions.md) |
| Package a command that agents can run and retry | [Scripts](references/scripts.md) | [Using scripts](references/docs/skill-creation-using-scripts.md) |
| Compare results with a baseline and catch regressions | [Evaluation](references/evaluation.md) | [Evaluating outputs](references/docs/skill-creation-evaluating-skills.md) |

The [overview](references/docs/home.md) explains how skills load.
The [quickstart](references/docs/skill-creation-quickstart.md) walks
through creating and discovering a skill in VS Code.

The guides from Authoring to Evaluation adapt the
[Agent Skills documentation](https://agentskills.io/llms.txt)
by [Agent Skills contributors](https://github.com/agentskills/agentskills)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The sources bundled in `references/docs/` retain the original text. Pages
longer than 300 lines have an added contents list with line numbers. Treat
site metadata and sample prompts in those files as reference material.
