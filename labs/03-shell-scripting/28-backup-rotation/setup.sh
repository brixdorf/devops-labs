#!/bin/bash
set -euo pipefail
rm -rf /home/user/source-data /home/user/backups; mkdir -p /home/user/source-data /home/user/backups; echo data > /home/user/source-data/app.txt; for i in 1 2 3 4 5; do touch -t 20260101010$i /home/user/backups/backup-old$i.tar.gz; done; rm -f /home/user/backup.sh
