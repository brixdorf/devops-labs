#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete move-file"
printf '%s\n' "fundamentals" "move-file" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
