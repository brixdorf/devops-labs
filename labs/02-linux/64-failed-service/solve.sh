#!/bin/bash
set -euo pipefail
echo root-cause=permission-denied-config > /home/user/diagnosis.txt
chmod 640 /home/user/demo/app.conf
