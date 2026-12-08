#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete three-way-merge"
printf '%s\n' "branching" "three-way-merge" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
