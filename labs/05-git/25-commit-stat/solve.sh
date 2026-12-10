#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete commit-stat"
printf '%s\n' "history" "commit-stat" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
