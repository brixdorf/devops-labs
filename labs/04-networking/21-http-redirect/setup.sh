#!/bin/bash
set -euo pipefail
printf '%s\n' '301 http://site/ -> https://site/' '302 https://site/ -> https://site/app' '200 https://site/app' > /home/user/redirect-chain.txt; rm -f /home/user/redirect.txt
