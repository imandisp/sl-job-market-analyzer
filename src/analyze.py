import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def main():
    df = pd.read_csv("../data/processed/skill_counts.csv").sort_values("count", ascending=False).head(10)

    plt.figure(figsize=(10, 6))
    plt.bar(df["skill"], df["count"])
    plt.xticks(rotation=45, ha="right")
    plt.title("Top 10 Skills in Sri Lanka IT Jobs (ITPro.lk)")
    plt.xlabel("Skill")
    plt.ylabel("Count")
    plt.tight_layout()

    out_file = Path("../data/processed/top_skills.png")
    plt.savefig(out_file, dpi=200)
    plt.show()

    print(f"Saved plot to {out_file}")

if __name__ == "__main__":
    main()