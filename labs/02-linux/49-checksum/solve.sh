#!/bin/bash
set -euo pipefail
cd /home/user && sha256sum image.bin > image.sha256
