from src.topic_picker import pick_topic
from src.article_fetcher import fetch_articles
from src.summarise_articles import summarise_articles
from src.compare_summaries import compare_summaries
from src.email_utils import send_email
from src.pushover_utils import send_pushover
from src.utils import safe_print, log_error, log_success
import os
from dotenv import load_dotenv

load_dotenv()

def main():
    try:
        safe_print("Step 1: Starting main()")

        # Step 2: Topic Selection
        safe_print("Step 2: Prompting for topic...")
        topic = pick_topic()
        safe_print(f"Step 3: Topic selected → {topic}")

        # Step 4: Fetch Articles
        safe_print("Step 4: Calling fetch_articles...\n")
        articles = fetch_articles(topic)
        safe_print(f"Step 5: Fetched {len(articles)} article(s).\n")

        if len(articles) < 2:
            safe_print("[!] Not enough articles found to compare.")
            return

        # Step 6: Summarise Articles
        safe_print("Step 6: Calling summarise_articles...\n")
        summary_paths = summarise_articles(articles, topic)
        safe_print(f"Step 7: Summaries saved to {summary_paths}\n")

        # Step 8–11: Compare Summaries
        safe_print("Step 8: Reading summaries for comparison...")
        report_path = compare_summaries(summary_paths)
        safe_print("Step 12: Report written to file.")

        # Step 13: Notify via Pushover
        safe_print("Step 13: Sending Pushover notification...")
        send_pushover(f"Comparison report ready for: {topic}")

        # Step 14: Send Email
        safe_print("Step 14: Sending email...")
        to_email = os.getenv("EMAIL_ADDRESS")
        body = f"Here is your article comparison report on: {topic}"
        send_email(
            subject="Article Comparison Report",
            body=body,
            to_email=to_email,
            attachments=[report_path] + summary_paths
        )

        # Step 15: Success!
        safe_print("Step 15: Process completed successfully!")
        log_success(f"Report and summaries sent successfully for topic: {topic}")

    except Exception as e:
        log_error(e)
        safe_print("[!] A critical error occurred. Check logs/error_log.txt for details.")

if __name__ == "__main__":
    main()
