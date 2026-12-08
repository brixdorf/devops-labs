#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete ignore-negation"
printf '%s\n' "fundamentals" "ignore-negation" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
