# Complete solution

```bash
awk '$NF=="REACHABLE"{print $1}' /home/user/neighbors.txt | sort > /home/user/reachable.txt
```
