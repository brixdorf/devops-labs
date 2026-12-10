#!/bin/bash
set -euo pipefail
awk "{s+=\$2} END{print "total=" s}" /home/user/requests.txt > /home/user/requests.sum
