import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path

def clean_html(text):
    if pd.isna(text):
        return ""
    return BeautifulSoup(str(text), "html.parser").get_text(" ", strip=True)

def main():
    in_file = Path("../data/raw/itpro_jobs_raw.csv")
    out_file = Path("../data/processed/itpro_jobs_clean.csv")

    df = pd.read_csv(in_file)

    wanted = ["software", "developer", "engineer", "qa", "data", "devops", "machine learning"]

    df = df[df["title"].str.lower().apply(lambda x: any(word in x for word in wanted))]

    df["title"] = df["title"].fillna("").str.strip()
    df["company"] = df["company"].fillna("").str.strip()
    df["location"] = df["location"].fillna("Unknown").str.strip()
    df["summary"] = df["summary"].fillna("").apply(clean_html)
    df["description"] = df["description"].fillna("").apply(clean_html)

    df = df.drop_duplicates(subset=["id"])
    df = df[df["title"] != ""]

    out_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_file, index=False, encoding="utf-8")

    print(f"Saved cleaned data to {out_file}")
    print(df[["title", "company", "location"]].head())

if __name__ == "__main__":
    main()