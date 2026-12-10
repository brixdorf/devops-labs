#!/bin/bash
set -euo pipefail
xargs -r rm -- < /home/user/delete-list.txt
