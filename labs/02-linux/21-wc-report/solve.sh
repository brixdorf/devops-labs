#!/bin/bash
set -euo pipefail
wc -l < /home/user/access.log | tr -d " " > /home/user/access.count
