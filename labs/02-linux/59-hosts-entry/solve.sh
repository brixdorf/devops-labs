#!/bin/bash
set -euo pipefail
grep -qxF "10.10.0.15 api.internal" /home/user/hosts || echo "10.10.0.15 api.internal" >> /home/user/hosts
