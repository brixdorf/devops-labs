#!/bin/bash
set -euo pipefail
awk '$NF=="REACHABLE"{print $1}' /home/user/neighbors.txt | sort > /home/user/reachable.txt
