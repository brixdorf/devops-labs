#!/bin/bash
set -euo pipefail
getent hosts localhost | head -1 > /home/user/resolution.txt
