# Knowledge-base migration records

The 2026-11 knowledge-base overhaul wrote these two records. [test_knowledge.py](../../test_knowledge.py) uses them as fixtures:

- [example-migration-ledger.json](example-migration-ledger.json): every legacy catalog alias must still resolve, and retired entries must stay archived.
- [package-relocations.json](package-relocations.json): relocated example models and renders must keep their recorded SHA-256 (`current_sha256` where a change is recorded).

They are kept unchanged. Paths inside them under `docs/plans/` and `docs/reports/` name files that were removed on 2026-12-13; read those from git history, e.g. `git show 5e3f7b7a:docs/plans/knowledge-base-overhaul/implementation.md`.
