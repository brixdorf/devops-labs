# Complete solution

```bash
cat > /home/user/health-check.sh <<'EOF'
#!/bin/bash
pass=0 fail=0
while IFS=, read -r name status; do if [[ $status == 200 ]]; then echo "$name PASS"; ((pass+=1)); else echo "$name FAIL"; ((fail+=1)); fi; done < "$1"
echo "passed=$pass failed=$fail"
(( fail == 0 ))
EOF
chmod +x /home/user/health-check.sh
```
