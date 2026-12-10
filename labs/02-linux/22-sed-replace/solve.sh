#!/bin/bash
set -euo pipefail
sed -i "s/^PORT=8080$/PORT=9090/" /home/user/service.env
