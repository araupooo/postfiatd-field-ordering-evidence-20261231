# Hosted CI evidence

Workflows in this repository:
- generate-evidence (.github/workflows/evidence.yml, manual dispatch): runs
  harness.py, a clean-copy rerun with byte comparison, the upstream pin check,
  generates MANIFEST.sha256, runs the tamper check into logs/tamper.log, then
  regenerates the final manifest and commits logs/ and MANIFEST.sha256.
- verify-evidence (.github/workflows/verify.yml, push and manual dispatch):
  reruns harness.py and byte-compares with logs/harness.log, checks
  MANIFEST.sha256 with sha256sum -c, and checks the upstream pin.
- tamper-abort-expected-failure (.github/workflows/tamper.yml, manual dispatch
  only): appends a tamper line to harness.py, then runs sha256sum -c
  MANIFEST.sha256. This run is EXPECTED TO FAIL with harness.py: FAILED.

Status at authoring time: no hosted run had completed yet. Run permalinks are
recorded in the submission notes once runs finish; a queued or failed run is
never described as passed. Logs committed by generate-evidence are unedited.
