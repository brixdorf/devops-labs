#!/bin/bash
set -euo pipefail
rm -rf /home/user/pressure /home/user/pressure-after.txt; mkdir -p /home/user/pressure; dd if=/dev/zero of=/home/user/pressure/old.cache bs=1024 count=64 status=none; dd if=/dev/zero of=/home/user/pressure/new.cache bs=1024 count=8 status=none; echo keep > /home/user/pressure/database.dat; touch -d '10 days ago' /home/user/pressure/old.cache
