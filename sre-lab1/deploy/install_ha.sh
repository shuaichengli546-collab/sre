#!/usr/bin/env bash
set -e
apt-get update
apt-get install -y haproxy keepalived
cp /opt/sre-lab/ha/haproxy.cfg /etc/haproxy/haproxy.cfg
ROLE=${ROLE:-master}
if [ "$ROLE" = "master" ]; then
  cp /opt/sre-lab/ha/keepalived-master.conf /etc/keepalived/keepalived.conf
else
  cp /opt/sre-lab/ha/keepalived-backup.conf /etc/keepalived/keepalived.conf
fi
systemctl enable haproxy keepalived
systemctl restart haproxy keepalived

