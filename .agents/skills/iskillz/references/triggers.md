# Test when a skill activates

Use the client's execution trace to separate discovery failures, missed
activations and errors that happen after the skill loads.

## Locate the failure

1. Confirm that the client lists the intended skill and sees its current
   name and description. If absent, check the client's discovery settings
   and the skill layout in `references/validation.md`.
2. Try a realistic request without explicitly invoking the skill. Inspect
   logs or tool history for a read of the target `SKILL.md`. A convincing
   answer alone gives no evidence that the skill loaded.
3. If the skill loaded on the right task but produced poor work, use
   `references/evaluation.md`. If it loaded on the wrong task or missed
   one, work on the description. Agents may skip skills for trivial tasks.

## Define the boundary

Write a short description naming the outcome and the situations where the
skill helps. Include a “Use when” clause covering indirect requests. Keep
the field within 1,024 characters. Instructions buried in the body become
visible only after activation.

For example, test `iskillz` itself with these requests.

| Should load? | Request |
| --- | --- |
| Yes | “Turn our release checklist into a reusable skill with a verification step.” |
| Yes | “Make our agents good at this SDK. The docs are at this URL.” |
| Yes | “Our review skill opens on every Markdown edit. Can you narrow it and test the fix?” |
| No | “Run the release checklist on this week's build and report the failures.” |
| No | “Fix the broken links in our SDK docs and update the quickstart.” |

For a fuller test, collect 8–10 prompts of each kind. Vary wording, detail
and complexity. Include close misses that share vocabulary with the task.
Record each `query` and its Boolean `should_trigger` label before testing.

## Compare revisions

1. Shuffle once. Reserve about 40% for validation, keeping both labels in
   each set. Use the same split for every revision.
2. Measure the original description and each candidate on both sets.
   Start with three independent runs per prompt. Divide loads by runs.
   With a 0.5 threshold, two or three loads pass a positive case and zero
   or one passes a negative case.
3. Revise from training failures only. For misses, name the missing user
   goal. For unwanted activations, clarify which action belongs to the
   neighboring skill. Avoid copying individual test phrases.
4. Stop when training cases pass or gains stall. Keep the candidate with
   the highest fraction of validation prompts passing. Apply it to the
   frontmatter, verify the length and try 5–10 fresh mixed prompts.

## Source document

- `references/docs/skill-creation-optimizing-descriptions.md`
