#!/bin/bash
set -euo pipefail
printf '%s\n' network=192.168.10.0 broadcast=192.168.10.255 usable_hosts=254 > /home/user/cidr.txt
