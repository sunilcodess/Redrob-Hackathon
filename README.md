# Redrob Hackathon – AI Candidate Ranking System

## Overview

This project ranks candidates for an AI Search & Ranking role using:

* Candidate skills
* Years of experience
* Career history
* Redrob platform signals
* Search, ranking and retrieval experience

The system processes the complete candidate dataset and generates a ranked list of the Top 100 candidates.

---

## Approach

### 1. Skills Matching

Candidates receive points for relevant AI skills such as:

* Python
* NLP
* Machine Learning
* Deep Learning
* RAG
* Pinecone
* Qdrant
* FAISS
* Embeddings
* LoRA
* Fine-tuning LLMs

### 2. Experience Scoring

Preference is given to candidates with:

* 5–9 years experience (highest weight)
* 10–12 years experience (reduced weight)
* Above 12 years experience (penalty)

### 3. Redrob Signals

Additional signals used:

* Open to Work
* Recruiter Response Rate
* Notice Period
* GitHub Activity
* Interview Completion Rate

### 4. Career History Analysis

Extra weight is assigned for evidence of:

* Ranking systems
* Retrieval systems
* Recommendation engines
* Embeddings
* Pinecone
* Milvus
* Qdrant
* FAISS
* NDCG
* MRR
* A/B Testing

---

## Output

The system generates:

submission.csv

Columns:

* candidate_id
* rank
* score
* reasoning

---

## Validation

Submission file checks:

* 100 unique candidates
* Rank range: 1–100
* No duplicate candidate IDs
* Correct CSV format
* Reasoning included for every candidate

---

## Files

* src/final_top100.py → Generates final submission
* src/full_dataset_ranker.py → Candidate scoring and ranking
* submission.csv → Final output

---

## Author

Sunil Kumawat
