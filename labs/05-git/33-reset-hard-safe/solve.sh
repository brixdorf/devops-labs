#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete reset-hard-safe"
printf '%s\n' "undo" "reset-hard-safe" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
