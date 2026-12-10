#!/bin/bash
set -euo pipefail
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete choose-ours"
printf '%s\n' "conflicts" "choose-ours" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
