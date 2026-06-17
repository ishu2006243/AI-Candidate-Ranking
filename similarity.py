import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Read first candidate
with open("data/candidates.jsonl", "r", encoding="utf-8-sig") as file:
    for line in file:
        line = line.strip()
        if line:
            candidate = json.loads(line)
            break

# Candidate text
candidate_text = (
    candidate["profile"]["headline"] + " " +
    candidate["profile"]["summary"] + " " +
    " ".join(skill["name"] for skill in candidate["skills"])
)

# Job description text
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

# TF-IDF similarity
vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform([job_text, candidate_text])

score = cosine_similarity(vectors[0], vectors[1])[0][0]

print("Similarity Score:", score)