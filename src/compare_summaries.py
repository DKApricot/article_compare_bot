# src/compare_articles.py

import os
from dotenv import load_dotenv
from openai import OpenAI
from src.utils import safe_print

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

REPORT_DIR = "data/summaries"
OUTPUT_FILE = os.path.join(REPORT_DIR, "comparison_report.txt")

def load_summaries():
    summary_files = sorted(f for f in os.listdir(REPORT_DIR) if f.startswith("summary_"))
    if len(summary_files) < 2:
        raise ValueError("Not enough summaries found to compare.")
    
    summaries = []
    for f in summary_files:
        with open(os.path.join(REPORT_DIR, f), "r", encoding="utf-8") as file:
            summaries.append((f, file.read()))
    return summaries

def compare_summaries(summary_a, summary_b):
    prompt = f"""You are an assistant helping a student critically compare two perspectives.

Each summary below represents a different article on the same topic.

Your task is to:
- Identify **points of agreement**
- Identify **points of disagreement**
- Compare **tone and bias**
- Highlight any **unique perspectives or assumptions**

Format the result with clear section headers and bullet points.

---

**Article A Summary:**
{summary_a}

---

**Article B Summary:**
{summary_b}
"""

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5
    )
    return response.choices[0].message.content.strip()

def main():
    summaries = load_summaries()
    summary_a = summaries[0][1]
    summary_b = summaries[1][1]

    safe_print("Comparing summaries with GPT-4...")
    comparison = compare_summaries(summary_a, summary_b)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(comparison)
    safe_print(f"✅ Comparison saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
