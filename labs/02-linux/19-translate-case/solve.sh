#!/bin/bash
set -euo pipefail
tr "[:upper:]" "[:lower:]" < /home/user/environments.txt > /home/user/environments.lower
