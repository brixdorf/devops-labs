#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete oneline-log"
printf '%s\n' "history" "oneline-log" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
