# Complete solution

```bash
cat > /home/user/options.sh <<'EOF'
#!/bin/bash
source_path= destination= verbose=false
while getopts ':s:d:v' opt; do case $opt in s) source_path=$OPTARG;; d) destination=$OPTARG;; v) verbose=true;; *) exit 2;; esac; done
[[ -n $source_path && -n $destination ]] || exit 2
printf 'source=%s\ndestination=%s\nverbose=%s\n' "$source_path" "$destination" "$verbose"
EOF
chmod +x /home/user/options.sh
```
