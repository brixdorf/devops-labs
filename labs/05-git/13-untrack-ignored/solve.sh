#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete untrack-ignored"
printf '%s\n' "fundamentals" "untrack-ignored" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
