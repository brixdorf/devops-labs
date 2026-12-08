# Complete solution

```bash
cat > /home/user/greet.sh <<'EOF'
#!/bin/bash
main(){ [[ $# -eq 1 ]] || return 2; printf 'hello %s\n' "$1"; }
main "$@"
EOF
chmod +x /home/user/greet.sh
```
