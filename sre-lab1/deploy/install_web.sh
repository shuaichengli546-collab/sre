#!/usr/bin/env bash
set -e
apt-get update
apt-get install -y python3-venv
cd /opt
[ -d sre-lab ] || git clone https://example.com/sre-lab.git || true
cd sre-lab/web
chmod +x run.sh
./run.sh

