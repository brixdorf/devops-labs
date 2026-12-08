#!/bin/bash
set -euo pipefail
rm -f /home/user/firewall-diagnosis.txt; echo "LISTEN present; incoming SYN; firewall counter increments; no SYN-ACK" > /home/user/firewall-evidence.txt
