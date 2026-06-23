import json
import csv

AI_SKILLS = [
    "Python",
    "NLP",
    "Machine Learning",
    "Deep Learning",
    "LLM",
    "RAG",
    "Milvus",
    "Pinecone",
    "Qdrant",
    "FAISS",
    "Embeddings",
    "LoRA",
    "Fine-tuning LLMs"
]

results = []
with open("data/candidates.jsonl.gz", "r", encoding="utf-8") as f:
    for line in f:

        candidate = json.loads(line)
        score = 0

        # Skills Score
        skills = [s["name"] for s in candidate["skills"]]
        for skill in skills:
            if skill in AI_SKILLS:
                score += 10

        # Experience Score
        exp = candidate["profile"]["years_of_experience"]

        # JD: 5-9 years preferred
        if exp < 5:
            continue
        if exp > 12:
            continue

        if 5 <= exp <= 9:
            score += 20
        elif 10 <= exp <= 12:
            score += 10

        # Redrob Signals
        signals = candidate["redrob_signals"]

        if signals["open_to_work_flag"]:
            score += 15

        if signals["recruiter_response_rate"] > 0.5:
            score += 15
        elif signals["recruiter_response_rate"] > 0.3:
            score += 8

        if signals["notice_period_days"] <= 30:
            score += 10
        elif signals["notice_period_days"] <= 60:
            score += 5

        if signals["github_activity_score"] > 50:
            score += 10

        if signals["interview_completion_rate"] > 0.7:
            score += 10

        # Career History Score
        for job in candidate["career_history"]:

            desc = job["description"].lower()

            if "ranking" in desc:
                score += 25

            if "retrieval" in desc:
                score += 25

            if "embedding" in desc:
                score += 20

            if "recommendation" in desc:
                score += 20

            if "pinecone" in desc:
                score += 15

            if "milvus" in desc:
                score += 15

            if "qdrant" in desc:
                score += 15

            if "faiss" in desc:
                score += 15

            if "a/b" in desc:
                score += 10

            if "ndcg" in desc:
                score += 10

            if "mrr" in desc:
                score += 10

        results.append({
            "id": candidate["candidate_id"],
            "score": score,
            "exp": exp,
            "skills": skills[:5]
        })

results = sorted(
    results,
    key=lambda x: x["score"],
    reverse=True
)

with open(
    "submission.csv",
    "w",
    newline="",
    encoding="utf-8"
) as csvfile:

    writer = csv.writer(csvfile)

    writer.writerow([
        "candidate_id",
        "rank",
        "score",
        "reasoning"
    ])
    rank = 1

    for r in results[:100]:

        reasoning = (
            f"{r['exp']} years experience. "
            f"Key skills: {', '.join(r['skills'])}."
        )

        writer.writerow([
            r["id"],
            rank,
            r["score"],
            reasoning
        ])
        rank += 1

print("submission.csv created successfully")
print("Top 100 candidates exported")