#!/bin/bash
set -euo pipefail
printf '%s\n' health-check resource-limits logs metrics alerts backup rollback runbook > /home/user/readiness.txt
