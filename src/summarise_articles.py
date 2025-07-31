import os
from openai import OpenAI
from src.utils import safe_print
import logging

logging.basicConfig(
    filename="logs/error_log.txt",
    level=logging.ERROR,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

openai_api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=openai_api_key)

def summarise_articles(article_list, topic=""):
    """
    Summarise each article and save the summary to a file.
    Returns a list of file paths to the saved summaries.
    """
    os.makedirs("data/summaries", exist_ok=True)
    summary_paths = []

    safe_print("Step 6: Calling summarise_articles...\n")

    for i, article in enumerate(article_list, 1):
        title = article[0]
        url = article[1]
        text = article[2]

        safe_print(f" → Summarising article {i} of {len(article_list)}")

        prompt = f"""You are an assistant helping a student understand contrasting viewpoints.

        This article was retrieved as part of a study on the topic: "{topic}"

Summarise the following article in 4–6 bullet points. Focus on:
- The article’s main argument or message
- Supporting evidence or reasoning
- Any noticeable tone or bias
- Its position within a debate, if relevant

Title: {title}
URL: {url}
Article:
{text[:4000]}"""

        try:
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5
            )

            summary = response.choices[0].message.content.strip()
            filename = f"summary_{i}.txt"
            filepath = os.path.join("data/summaries", filename)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(summary)

            summary_paths.append(filepath)

        except Exception as e:
            safe_print(f"[X] Error summarising article {i}: {e}")
            logging.error(f"Error summarising article {i}: {e}")

    safe_print("Step 7: Summaries saved to file.\n")
    return summary_paths