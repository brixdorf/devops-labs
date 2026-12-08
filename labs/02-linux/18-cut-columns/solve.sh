#!/bin/bash
set -euo pipefail
cut -d: -f1 /home/user/accounts.txt > /home/user/usernames.txt
