#!/usr/bin/env bash
# Simple Alertmanager webhook handler
set -e
logfile="/var/log/sre-alerts.log"
ts=$(date -Iseconds)
payload=$(cat)
echo "$ts $payload" >> "$logfile"

# Auto-recover example
if echo "$payload" | grep -q '"alertname":"HTTPDown"'; then
  systemctl restart haproxy || true
  systemctl restart gunicorn || true
fi

