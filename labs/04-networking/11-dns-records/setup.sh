#!/bin/bash
set -euo pipefail
printf '%s\n' 'api A 10.10.0.20' 'www CNAME api.internal' 'internal MX 10 mail.internal' > /home/user/zone.txt; rm -f /home/user/dns-records.txt
