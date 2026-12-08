# Complete solution

```bash
cat > /home/user/preflight.sh <<'EOF'
#!/bin/bash
config=${1-}; required=${2-}; port=${3-}; failed=0
check(){ if "$@"; then echo "$1 PASS"; else echo "$1 FAIL"; failed=1; fi; }
check config test -r "$config"
check environment grep -Eq '^APP_ENV=.+$' "$config"
free=$(df -Pm /home/user | awk 'NR==2{print $4}')
check disk test "$free" -ge "${required:-999999999}"
check port bash -c '[[ $1 =~ ^[0-9]+$ ]] && (( $1>=1 && $1<=65535 ))' _ "$port"
if ((failed)); then echo BLOCKED; exit 1; else echo READY; fi
EOF
chmod +x /home/user/preflight.sh
```
