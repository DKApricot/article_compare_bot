# Article Compare Bot

A fully automated Python tool that:
1. Selects or prompts for a study topic
2. Fetches recent academic research articles from the Semantic Scholar API
3. Summarises each article using GPT-4
4. Compares summaries to identify overlaps, contrasts, and notable points
5. Generates a comparison report
6. Emails you the report and summaries as attachments
7. Sends a Pushover notification (optional)
8. Logs errors and successes

## Features

- Auto or manual topic selection from `study_topics.txt`
- Resilient logging (`logs/error_log.txt`, `logs/success_log.txt`)
- GPT-4 powered summaries
- Easy-to-read comparison reports in `data/reports/`
- `.env` configuration for API keys and settings

## Requirements

- Python 3.10+
- OpenAI API key
- Semantic Scholar API key
- SMTP email credentials or local mail server (e.g. MailHog)
- Optional: Pushover API key

## Installation

```bash
git clone https://github.com/yourusername/article_compare_bot.git
cd article_compare_bot
python -m venv venv
venv\Scripts\activate  # or source venv/bin/activate on macOS/Linux
pip install -r requirements.txt
```

## Environment setup

Create a `.env` file with the following variables:

```env
OPENAI_API_KEY=your_openai_key
SEMANTIC_SCHOLAR_API_KEY=your_semantic_scholar_key
EMAIL_ADDRESS=you@example.com
EMAIL_USERNAME=you@example.com
EMAIL_PASSWORD=yourpassword
PUSHOVER_USER_KEY=optional_pushover_user_key
PUSHOVER_API_TOKEN=optional_pushover_api_token
```
## Running

```bash
python main.py
```

## Logging

- Errors: `logs/error_log.txt`
- Successes: `logs/success_log.txt`

## Folder Structure

```
article_compare_bot/
├── data/
│   ├── summaries/
│   └── reports/
├── logs/
│   ├── error_log.txt
│   └── success_log.txt
├── src/
│   └── (all your modules)
├── study_topics.txt
├── .env
└── main.py
```


