import json

with open("data/candidates.jsonl", "r", encoding="utf-8-sig") as file:
    for line in file:
        line = line.strip()
        if line:
            candidate = json.loads(line)
            break

print(candidate["redrob_signals"].keys())