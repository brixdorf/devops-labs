#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete short-hash"
printf '%s\n' "history" "short-hash" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
