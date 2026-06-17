import json

with open("data/candidates.jsonl", "r", encoding="utf-8-sig") as file:
    for line in file:
        line = line.strip()
        if line:
            candidate = json.loads(line)
            break

print("\nCandidate ID:")
print(candidate["candidate_id"])

print("\nProfile:")
print(candidate["profile"])

print("\nSkills:")
print(candidate["skills"])

print("\nCareer History:")
print(candidate["career_history"])

print("\nRedRob Signals:")
print(candidate["redrob_signals"])