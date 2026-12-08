#!/bin/bash
set -euo pipefail
comm -13 /home/user/current.txt /home/user/desired.txt > /home/user/missing.txt
