#!/bin/bash
set -euo pipefail
grep ERROR /home/user/app.log > /home/user/errors.log
