import requests
import pandas as pd
from pathlib import Path

API_URL = "https://itpro.lk/api/v1/jobs"

def fetch_jobs():
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()
    return response.json()

def main():
    jobs = fetch_jobs()

    rows = []
    for job in jobs:
        rows.append({
            "id": job.get("id"),
            "title": job.get("title"),
            "company": job.get("company"),
            "location": job.get("location"),
            "type_id": job.get("type_id"),
            "category_id": job.get("category_id"),
            "created_on": job.get("created_on"),
            "website": job.get("website"),
            "summary": job.get("summary"),
            "description": job.get("description"),
        })

    df = pd.DataFrame(rows)

    out_dir = Path("../data/raw")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "itpro_jobs_raw.csv"
    df.to_csv(out_file, index=False, encoding="utf-8")

    print(f"Saved {len(df)} jobs to {out_file}")
    print(df.head())

if __name__ == "__main__":
    main()