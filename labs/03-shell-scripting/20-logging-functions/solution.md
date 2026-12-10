# Complete solution

```bash
cat > /home/user/logging.sh <<'EOF'
#!/bin/bash
_log(){ local level=$1; shift; printf '%s %s %s\n' "$(date -u +%FT%TZ)" "$level" "$*"; }
log_info(){ _log INFO "$@"; }
log_error(){ _log ERROR "$@" >&2; }
EOF
chmod +x /home/user/logging.sh
```
