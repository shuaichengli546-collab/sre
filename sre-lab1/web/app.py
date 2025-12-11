from flask import Flask, request, jsonify
import time
import psutil
import random

app = Flask(__name__)


@app.route("/")
def index():
    return "Hello SRE!", 200


@app.route("/healthz")
def health():
    return "ok", 200


@app.route("/metrics")
def metrics():
    cpu = psutil.cpu_percent(interval=0.1)
    mem = psutil.virtual_memory().percent
    body = (
        f"sre_app_cpu_percent {cpu}\n"
        f"sre_app_mem_percent {mem}\n"
    )
    return body, 200, {"Content-Type": "text/plain; version=0.0.4"}


@app.route("/work")
def work():
    delay = float(request.args.get("delay", random.uniform(0, 0.6)))
    time.sleep(delay)
    if random.random() < 0.05:
        return "error", 500
    return jsonify({"delay": delay, "status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

