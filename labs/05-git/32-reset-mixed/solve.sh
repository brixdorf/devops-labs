#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete reset-mixed"
printf '%s\n' "undo" "reset-mixed" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
