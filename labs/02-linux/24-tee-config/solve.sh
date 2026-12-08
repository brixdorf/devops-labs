#!/bin/bash
set -euo pipefail
echo FEATURE_X=enabled | tee /home/user/feature.env >/dev/null
