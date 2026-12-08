#!/bin/bash
set -euo pipefail
PATCH=${1:-AWS.patch}
[[ -f "$PATCH" ]] || { echo "Patch not found: $PATCH" >&2; exit 2; }
git apply --check "$PATCH"
git apply "$PATCH"
printf 'AWS labs: '
find labs/20-aws -mindepth 1 -maxdepth 1 -type d | wc -l
bad=$(find labs/20-aws -mindepth 2 -name lab.yaml -exec grep -L '^topic: aws$' {} +)
[[ -z "$bad" ]] || { printf '%s\n' "$bad"; exit 1; }
PYTHONDONTWRITEBYTECODE=1 python3 -m compileall -q labs/20-aws
find labs/20-aws -type f \( -name setup.sh -o -name solve.sh \) -print0 | xargs -0 -n1 bash -n
sudo docker compose up -d --build
sudo docker compose ps
if sudo docker compose logs --since=2m app 2>&1 | grep -q 'Lab problem'; then
  sudo docker compose logs --since=2m app 2>&1 | grep 'Lab problem'
  exit 1
fi
git add labs/20-aws
echo 'AWS.patch applied; definitions validated; Docker rebuilt; labs staged.'
