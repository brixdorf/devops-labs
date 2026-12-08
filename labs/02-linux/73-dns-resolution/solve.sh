#!/bin/bash
set -euo pipefail
getent hosts app.internal > /home/user/dns-result.txt
