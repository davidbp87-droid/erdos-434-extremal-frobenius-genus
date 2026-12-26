#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 code/enumerate.py 24
nice -n 10 python3 code/adversarial.py
echo "PASS publish-434"
