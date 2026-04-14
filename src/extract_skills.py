import pandas as pd
import re
from pathlib import Path

SKILLS = [
    "python", "java", "javascript", "typescript", "c#", "c++", "php", "go",
    "react", "angular", "node", "spring boot", "django", "laravel",
    "mysql", "postgresql", "mongodb",
    "docker", "kubernetes", "aws", "git", "github", "rest api"
]

def contains_skill(text, skill):
    pattern = r"\b" + re.escape(skill) + r"\b"
    return bool(re.search(pattern, text.lower()))

def main():
    in_file = Path("../data/processed/itpro_jobs_clean.csv")
    out_file = Path("../data/processed/skill_counts.csv")

    df = pd.read_csv(in_file)
    df["full_text"] = (df["title"].fillna("") + " " + df["description"].fillna("")).str.lower()

    counts = []
    for skill in SKILLS:
        count = df["full_text"].apply(lambda x: contains_skill(x, skill)).sum()
        counts.append({"skill": skill, "count": int(count)})

    skills_df = pd.DataFrame(counts).sort_values("count", ascending=False)
    skills_df.to_csv(out_file, index=False)

    print(skills_df.head(15))

if __name__ == "__main__":
    main()