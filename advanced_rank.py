import json

# Read first candidate
with open("data/candidates.jsonl", "r", encoding="utf-8-sig") as file:
    for line in file:
        line = line.strip()
        if line:
            candidate = json.loads(line)
            break

# ---- Similarity Score ----
# Temporary value (replace later with actual TF-IDF similarity)
similarity_score = 0.11

# ---- Experience Score ----
years = candidate["profile"]["years_of_experience"]

if 5 <= years <= 9:
    experience_score = 1
else:
    experience_score = 0.5

# ---- Other Scores ----
github_score = candidate["redrob_signals"]["github_activity_score"] / 10
response_score = candidate["redrob_signals"]["recruiter_response_rate"]
interview_score = candidate["redrob_signals"]["interview_completion_rate"]
open_to_work_score = 1 if candidate["redrob_signals"]["open_to_work_flag"] else 0

# ---- Final Score ----
final_score = (
    0.4 * similarity_score +
    0.2 * experience_score +
    0.1 * github_score +
    0.1 * response_score +
    0.1 * interview_score +
    0.1 * open_to_work_score
)

print("Final Score =", round(final_score, 4))