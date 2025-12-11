#!/usr/bin/env bash
set -e
apt-get update
apt-get install -y prometheus prometheus-node-exporter prometheus-blackbox-exporter grafana
cp /opt/sre-lab/monitor/prometheus.yml /etc/prometheus/prometheus.yml
cp /opt/sre-lab/monitor/alert.rules.yml /etc/prometheus/alert.rules.yml
cp /opt/sre-lab/monitor/blackbox.yml /etc/prometheus/blackbox.yml
systemctl enable prometheus grafana-server
systemctl restart prometheus grafana-server

