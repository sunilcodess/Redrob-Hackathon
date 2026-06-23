import json

TARGET_ID = "CAND_0039754"

with open("data/candidates.jsonl.gz", "r", encoding="utf-8") as f:

    for line in f:
        candidate = json.loads(line)
        if candidate["candidate_id"] == TARGET_ID:

            print("\nNAME:")
            print(candidate["profile"]["headline"])

            print("\nEXPERIENCE:")
            print(candidate["profile"]["years_of_experience"])

            print("\nSKILLS:")
            for skill in candidate["skills"]:
                print("-", skill["name"])

            print("\nREDROB SIGNALS:")
            print(candidate["redrob_signals"])

            print("\nCAREER HISTORY:")
            for job in candidate["career_history"]:
                print("\nTITLE:", job["title"])
                print(job["description"])

            break