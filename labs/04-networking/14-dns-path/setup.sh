#!/bin/bash
set -euo pipefail
printf '%s\n' authoritative stub tld recursive root > /home/user/dns-path.raw; rm -f /home/user/dns-path.txt
