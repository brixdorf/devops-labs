# Complete solution

```bash
cat > /home/user/backup.sh <<'EOF'
#!/bin/bash
set -euo pipefail
src=$1 dest=$2
mkdir -p "$dest"
stamp=$(date -u +%Y%m%d%H%M%S%N)
tar -czf "$dest/backup-$stamp.tar.gz" -C "$src" .
find "$dest" -maxdepth 1 -type f -name 'backup-*.tar.gz' -printf '%T@ %p\n' | sort -nr | tail -n +6 | cut -d' ' -f2- | xargs -r rm --
EOF
chmod +x /home/user/backup.sh
```
