# SRE Lab 项目

本项目用于在本地 Ubuntu 虚机上练习监控、告警、可视化、高可用和日志分析。包含 Flask Web 服务、Prometheus + Grafana、HAProxy + Keepalived、简单告警处理脚本以及日志分析示例。

## 目录

- `web/` Flask 应用与启动脚本
- `monitor/` Prometheus、Blackbox、告警规则与 Grafana 面板
- `alerts/` 告警 webhook 处理脚本（Shell/Python）
- `ha/` HAProxy 与 Keepalived 主备配置
- `logs/` 示例日志与分析脚本
- `deploy/` 安装/部署脚本示例

## 快速开始（单机）

1. 启动 Web 应用
   ```bash
   cd web && chmod +x run.sh && ./run.sh
   ```
2. 启动 Node Exporter、Blackbox Exporter、Prometheus、Grafana（可用 apt 或二进制）
   - node_exporter: `./node_exporter --web.listen-address=:9100`
   - blackbox_exporter: `./blackbox_exporter --config.file=blackbox.yml`
   - prometheus: `./prometheus --config.file=prometheus.yml`
   - grafana: `grafana-server`
3. 导入 Grafana 面板：Grafana -> Import -> 上传 `monitor/dashboards/sre-lab-grafana.json`
4. 启动告警处理（可选）：`python3 alerts/alert_handler.py` 或将 `alerts/alert_handler.sh` 挂为 webhook
5. 触发演练：
   - 压测：`hey -z 60s -q 5 -c 20 http://localhost:5000/work?delay=0.2`
   - CPU 压测：`stress-ng --cpu 2 --timeout 120`
   - 延迟/错误：`curl "http://localhost:5000/work?delay=0.8"`

## 高可用（双机示例）

- 两台节点安装 HAProxy 与 Keepalived，使用相同的 `haproxy.cfg`，根据角色选择 `keepalived-master.conf` 或 `keepalived-backup.conf`。
- 虚拟 IP 示例：`10.0.0.100/24` 在 `eth0` 漂移；主优先级 150，备优先级 100。
- 后端指向两台 Flask 服务（可在同一台不同端口模拟）。

## 监控与告警

- Prometheus 抓取：自身、Node Exporter、Flask `/metrics`、Blackbox 探测 `/healthz`
- 告警规则示例：CPU >80%、内存 >80%、磁盘 >80%、HTTP 延迟 >500ms、HTTP 探测失败
- Grafana 面板：黑盒延迟/可用性、CPU、内存、磁盘

## 日志分析

- 应用输出 JSON 日志示例于 `logs/sample.log`
- `logs/log_analyzer.py` 计算计数、错误数、P95/P99、热门路径
- 可选 Filebeat + Logstash/ES 集中收集（配置示例在 README 内脚本注释）

## 可量化指标参考

- P95 响应时间 <500ms，错误率 <1%，CPU/内存/磁盘 <80%，站点可用性 ≥99.5%，告警响应时长与处理时长可在日志中统计。

