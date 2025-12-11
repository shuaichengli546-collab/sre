import json
import statistics
from collections import Counter

latencies = []
errors = 0
paths = Counter()

with open("sample.log", encoding="utf-8") as f:
    for line in f:
        rec = json.loads(line)
        latencies.append(rec["latency_ms"])
        paths[rec["path"]] += 1
        if rec["status"] >= 500:
            errors += 1

p95 = statistics.quantiles(latencies, n=20)[18]
p99 = statistics.quantiles(latencies, n=100)[98]
print(f"count={len(latencies)} p95={p95}ms p99={p99}ms errors={errors}")
print("top paths:", paths.most_common(5))

