#!/bin/bash
set -euo pipefail
head -n 10 /home/user/sequence.log | tail -n 5 > /home/user/window.log
