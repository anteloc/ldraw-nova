# Validate a skill and repair its layout

Run `iskillz check` after creating, renaming or splitting a skill.
It calls the Agent Skills validator and checks how files fit together.
Use the diagnostic to choose the repair, then repeat the same check.

## Check the format

The directory name and the YAML `name` must match exactly. Start
`SKILL.md` with a YAML mapping between two lines containing only `---`.
Follow it with the Markdown instructions.

| Field | What to check |
| --- | --- |
| `name` | Required, 1–64 characters. Use lowercase letters, digits and single hyphens between words. |
| `description` | Required, 1–1024 characters. State the task and when to activate. Quote YAML-sensitive text or use a folded block. |
| `license` | Optional license name or pointer to a bundled license. |
| `compatibility` | Optional, 1–500 characters. Include specific environment requirements only if needed. |
| `metadata` | Optional mapping of strings to strings. Quote numeric versions. |
| `allowed-tools` | Optional, experimental, space-separated tool names. Support varies by client. |

The specification shows `skills-ref validate ./my-skill`. The reference
package installed with iskillz exposes the command as `agentskills`. To
isolate format errors, run it with the target skill path. Prefix it with
`uv run` in a project that uses uv.

```sh
agentskills validate path/to/skill
```

For example, if the directory is `pdf-processing` and the YAML says
`PDF--Processing`, change the field to `pdf-processing`. When renaming
the skill itself, update the directory, field and discovery links together.

## Repair check failures

- **Nested skill** — Keep one `SKILL.md`. Move a subordinate procedure
  into a topic file, or separate an independent workflow into a sibling
  skill. Update links to the old path.
- **Root too long** — Aim below 500 lines and 5,000 tokens. The check
  estimates body tokens as characters divided by four. Extract occasional
  branches first. Leave a sentence explaining when to use each.
- **Unreachable file** — Link every file under `references/` directly
  from the root, including bundled source pages. For example, the root
  of this skill links to `references/authoring.md`.
- **Broken link** — Check case, extension and the resolved path. In a
  topic guide, use a backticked path from the skill root, such as
  `references/triggers.md`. A relative Markdown link there would
  resolve from the topic directory.
- **Check passes but execution fails** — Inspect script and asset paths,
  run documented commands and verify the resulting files. The checker
  does not execute examples or test activation.

## Source document

- `references/docs/specification.md`
