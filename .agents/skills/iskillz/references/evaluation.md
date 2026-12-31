# Evaluate a skill revision

Measure what changes in the work an agent delivers when it uses the skill.
If the agent never opens the skill, investigate discovery and selection
with `references/triggers.md` first.

## Set up a fair comparison

1. Before editing, copy the existing skill to a separate workspace for the
   baseline. For a new skill, use a run without the skill as the baseline.
2. Start with two or three realistic tasks, including an edge case. In the
   skill's `evals/evals.json`, record `skill_name` and an `evals` array. Give
   each case an `id`, a `prompt`, an `expected_output` and any input `files`.
   Keep reusable inputs in `evals/files/`.
3. Run each task in a fresh session per version. Give each run the same
   prompt and fresh copies of the same inputs. Expose only the version
   being tested. Keep expected outcomes and grading notes out of the prompt.
4. Save outputs outside the skill, grouped by iteration, case and version.
   Use `with_skill/outputs/` for the candidate and `old_skill/outputs/` or
   `without_skill/outputs/` for the baseline. Capture transcripts and any
   available token counts and duration when the run finishes.

## Example revision to this skill

Suppose a change to the authoring guide aims to prevent broken links when
splitting long instructions into separate files. Prepare a sample skill
with a long troubleshooting section and a link to an existing setup guide.

> Move troubleshooting out of SKILL.md so agents can load it separately.
> Keep the setup guide and all the recovery steps accessible.

Expect a shorter root and a separate troubleshooting guide. Inspect the
first outputs, then add observable `assertions` to the case and grade both
versions against them.

| Check | Evidence to collect |
| --- | --- |
| The root links directly to both guides. | Resolve each link from the root and record the files found. |
| All recovery steps survive the move. | Match each original failure and remedy to its location in the new guide. |
| Troubleshooting loads separately. | Check that the root no longer contains the full procedure. |

Add a second case where the troubleshooting guide already exists. Verify
that the update preserves its earlier remedies.

## Decide what to change

- Record pass or fail for each assertion in `grading.json`. Cite the artifact
  or missing evidence. Automate file and link checks. Review the actual text
  for clarity and usefulness, hiding version labels when possible.
- Compare raw counts and individual failures before summarizing time and
  token costs. Repeat inconsistent cases before drawing conclusions. A check
  that fails in both versions may point to a bad fixture or an unclear goal.
- Inspect the transcript at the first missed step. If agents moved content
  but left stale links, teach them to resolve links after moving files.
  Keep the failing case as a regression test.
- Rerun the whole set in a new iteration directory. Report gains, regressions,
  costs and untested cases. Stop when further edits yield little improvement.

For example file formats, see “Running evals” and “Grading outputs” in
`references/docs/skill-creation-evaluating-skills.md`.

## Source document

- `references/docs/skill-creation-evaluating-skills.md`
