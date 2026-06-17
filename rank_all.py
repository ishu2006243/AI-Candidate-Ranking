import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

job_text = """
Senior AI Engineer
Python
Embeddings
Retrieval systems
Vector databases
Ranking systems
NLP
Fine-tuning LLMs
Evaluation frameworks
"""

candidate_texts = []
candidate_ids = []

# Read all candidates
with open("data/candidates.jsonl", "r", encoding="utf-8-sig") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        candidate = json.loads(line)

        text = (
            candidate["profile"]["headline"] + " " +
            candidate["profile"]["summary"] + " " +
            " ".join(skill["name"] for skill in candidate["skills"])
        )

        candidate_texts.append(text)
        candidate_ids.append(candidate["candidate_id"])

# Fit TF-IDF once
all_texts = [job_text] + candidate_texts

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(all_texts)

job_vector = vectors[0]
candidate_vectors = vectors[1:]

similarities = cosine_similarity(job_vector, candidate_vectors)[0]

results = []

for i in range(len(candidate_ids)):
    results.append({
        "candidate_id": candidate_ids[i],
        "score": similarities[i]
    })

results.sort(key=lambda x: x["score"], reverse=True)

print("\nTop 10 Candidates:\n")

for candidate in results[:10]:
    print(candidate)