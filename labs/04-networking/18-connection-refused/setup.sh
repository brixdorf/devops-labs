#!/bin/bash
set -euo pipefail
rm -f /home/user/refused.txt; echo "SYN then RST; ss shows no LISTEN" > /home/user/evidence.txt
