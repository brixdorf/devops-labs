# Complete solution

```bash
cd /home/user/git-lab
git add task.txt
git commit -qm "feat: complete two-file-conflict"
printf '%s\n' "conflicts" "two-file-conflict" > competency.txt
git add competency.txt
git commit -qm "docs: record competency"
```
