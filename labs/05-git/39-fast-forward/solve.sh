#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete fast-forward"
printf '%s\n' "branching" "fast-forward" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
