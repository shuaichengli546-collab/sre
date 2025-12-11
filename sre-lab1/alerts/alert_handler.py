#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import subprocess
import datetime

LOG = "/var/log/sre-alerts.log"


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        ts = datetime.datetime.utcnow().isoformat()
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{ts} {body.decode()}\n")

        data = json.loads(body)
        alerts = data.get("alerts", [])
        for alert in alerts:
            name = alert.get("labels", {}).get("alertname")
            if name == "HTTPDown":
                subprocess.call(["systemctl", "restart", "haproxy"])

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8088), Handler).serve_forever()

