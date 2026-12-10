#!/bin/bash
set -euo pipefail
rm -rf /home/user/git-lab
mkdir -p /home/user/git-lab
cd /home/user/git-lab
git init -q -b main
git config user.name "DevOps Student"
git config user.email "student@example.invalid"
printf 'base\n' > README.md
git add README.md
git commit -qm "chore: initialize lab"
printf '%s\n' 'two-file-conflict' > task.txt
git switch -qc feature/work
