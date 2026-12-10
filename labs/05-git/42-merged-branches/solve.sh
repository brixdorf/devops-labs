#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete merged-branches"
printf '%s\n' "branching" "merged-branches" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
