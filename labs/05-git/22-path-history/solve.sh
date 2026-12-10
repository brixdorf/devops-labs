#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete path-history"
printf '%s\n' "history" "path-history" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
