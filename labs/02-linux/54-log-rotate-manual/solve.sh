#!/bin/bash
set -euo pipefail
mv /home/user/service/app.log /home/user/service/app.log.1
touch /home/user/service/app.log
