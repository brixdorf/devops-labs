#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete three-areas"
printf '%s\n' "fundamentals" "three-areas" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
