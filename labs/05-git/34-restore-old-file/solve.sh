#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete restore-old-file"
printf '%s\n' "undo" "restore-old-file" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
