# Solution approach

1. Create `/home/user/strict-report.sh`.
2. Start with `set -euo pipefail`.
3. Require `REPORT_SOURCE`; count matching `ERROR` lines and print `errors=N`.
