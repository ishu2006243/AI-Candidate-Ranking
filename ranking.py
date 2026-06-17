import json

with open("data/candidates.jsonl", "r", encoding="utf-8-sig") as file:
    for line in file:
        line = line.strip()
        if line:
            candidate = json.loads(line)
            break

profile_text = ""

# Profile
profile_text += candidate["profile"]["headline"] + " "
profile_text += candidate["profile"]["summary"] + " "

# Skills
skills_text = " ".join(
    skill["name"] for skill in candidate["skills"]
)

profile_text += skills_text + " "

# Career history
profile_text += str(candidate["career_history"])

print(profile_text[:1500])