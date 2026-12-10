#!/bin/bash
set -euo pipefail
rm -f /home/user/timeout.txt; echo "SYN retransmission; no SYN-ACK or RST" > /home/user/evidence-timeout.txt
