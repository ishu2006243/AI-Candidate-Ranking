import json
import pandas as pd

results = []

with open("data/candidates.jsonl", "r", encoding="utf-8-sig") as file:

    for line in file:

        line = line.strip()
        if not line:
            continue

        candidate = json.loads(line)

        # ---------------------------
        # Temporary similarity score
        # ---------------------------
        similarity_score = 0.11

        # ---------------------------
        # Experience Score
        # ---------------------------
        years = candidate["profile"]["years_of_experience"]

        if 5 <= years <= 9:
            experience_score = 1
        else:
            experience_score = 0.5

        # ---------------------------
        # Behavioral Signals
        # ---------------------------
        github_score = candidate["redrob_signals"]["github_activity_score"] / 10
        response_score = candidate["redrob_signals"]["recruiter_response_rate"]
        interview_score = candidate["redrob_signals"]["interview_completion_rate"]

        open_to_work_score = (
            1 if candidate["redrob_signals"]["open_to_work_flag"] else 0
        )

        # ---------------------------
        # Final Score
        # ---------------------------
        final_score = (
            0.4 * similarity_score
            + 0.2 * experience_score
            + 0.1 * github_score
            + 0.1 * response_score
            + 0.1 * interview_score
            + 0.1 * open_to_work_score
        )

        # ---------------------------
        # Reasoning
        # ---------------------------
        reasoning = (
            f"{years:.1f} yrs experience; "
            f"GitHub score {github_score:.2f}; "
            f"Interview completion {interview_score:.2f}; "
            f"Open to work = {candidate['redrob_signals']['open_to_work_flag']}"
        )

        results.append({
            "candidate_id": candidate["candidate_id"],
            "score": round(final_score, 4),
            "reasoning": reasoning
        })

# ---------------------------
# Sort by score
# ---------------------------
results.sort(key=lambda x: x["score"], reverse=True)

# ---------------------------
# Assign rank
# ---------------------------
for i, candidate in enumerate(results, start=1):
    candidate["rank"] = i

# ---------------------------
# Create DataFrame
# ---------------------------
df = pd.DataFrame(results)

# Keep required columns
df = df[["candidate_id", "rank", "score", "reasoning"]]

# Save CSV
df.to_csv("submission.csv", index=False)

print("submission.csv created successfully!")

# Print top 10 candidates
print("\nTop 10 Candidates:\n")
print(df.head(10))