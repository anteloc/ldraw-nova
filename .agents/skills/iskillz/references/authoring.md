# Turn a worked task into a skill

Start with one successful run. Extract the decisions another agent would
need to repeat the work on a different input.

## Draft the procedure

1. Collect the request, inputs, accepted output and corrections. Check
   project runbooks, schemas, review comments and fixes for the reasons
   behind each correction.
2. Name the outcome in one sentence. Keep steps that usually happen
   together, such as querying data and formatting the result. Give
   independent work such as database administration its own scope.
3. Replace case-specific values with instructions for finding them. Show
   where a filter comes from and how to choose a join key. Keep one
   concrete input and expected output to illustrate the procedure.
4. Choose a default method. State the condition for switching methods.
   Explain the goal where judgment matters. Give the exact sequence and
   checks where an omitted step could damage the result.

## Decide what to load

| If the agent needs… | Put it in… |
| --- | --- |
| The usual steps, acceptance check or a trap it may miss | `SKILL.md`, before the affected step |
| Details for a recognizable branch | `references/`, with a condition for opening the file in `SKILL.md` |
| A long or occasional output template | `assets/`, with a pointer from `SKILL.md` |
| The same parsing or validation logic on repeated runs | A tested helper in `scripts/` |

Remove background the agent already knows. If unsure whether a rule helps,
try the task without it and compare the results.

## Worked example — a PDF form skill

Suppose a run failed because the agent guessed the field name
`signature_date`. The form actually uses `signature_date_signed`. Hardcoding
the corrected name would break on a different form. Teach the lookup.

1. Extract the form's field names, types and required flags.
2. Map each supplied value to an extracted name. Keep the mapping separate
   from the PDF so it can be checked before writing.
3. Check every name, value type and required field against the extraction.
   If a name is missing, inspect the available names, correct the mapping
   and repeat the check.
4. Fill the form only after the mapping passes. Verify the resulting fields
   against the mapping.

## Revise after a run

Read the steps the agent took as well as the final result. If it tried
several tools, clarify the default. If it followed an irrelevant branch,
narrow the condition. If it repeated a corrected mistake, move the warning
to the decision point. Rerun the failing case and a previously successful
case using `references/evaluation.md`.

## Source document

- `references/docs/skill-creation-best-practices.md`
