#!/bin/bash
set -euo pipefail
mkdir -p /home/user/extracted
tar -xzf /home/user/package.tar.gz -C /home/user/extracted
