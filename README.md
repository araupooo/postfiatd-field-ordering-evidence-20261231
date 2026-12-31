# Postfiatd field-ordering serialization evidence

Canonical serialization field ordering at pinned postfiatd commit
0085a1ff885d6a446369cf73a4430f75af22be55: type-code/field-code sort key,
low/high field-ID encoding, and variable-length prefix boundaries.

All results are synthetic model evidence; postfiatd was not executed.

## Contents
- REPORT.md - source-cited claims and scope limits
- INDEX.md - per-claim case, expected value, and citation table
- harness.py - stdlib-only model, 30 explicit cases (F01-F16, V01-V10, S01-S04)
- scripts/verify_upstream.sh - upstream pin check (run with bash)
- logs/ - unedited hosted-CI output
- MANIFEST.sha256 - full 64-hex SHA-256 hashes
- ci-evidence.md - hosted-CI workflow description and status

## Run
python3 harness.py
bash scripts/verify_upstream.sh
sha256sum -c MANIFEST.sha256
