import json
from collections import Counter

counts = Counter()
with open("chat_log.jsonl") as f:
    for line in f:
        event = json.loads(line)
        counts[event.get("blocked") or "allowed"] += 1

print("Total events:", sum(counts.values()))
for k, v in counts.items():
    print(f"  {k}: {v}")