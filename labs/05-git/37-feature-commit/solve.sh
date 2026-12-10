#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete feature-commit"
printf '%s\n' "branching" "feature-commit" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
