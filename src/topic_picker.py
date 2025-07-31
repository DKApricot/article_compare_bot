import random
import sys
from src.utils import safe_print

def pick_topic(file_path="study_topics.txt"):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            topics = list(set(line.strip() for line in f if line.strip()))

        if not topics:
            safe_print(f"[!] No valid topics found in {file_path}.")
            return None

        safe_print(f"[i] {len(topics)} topics found in '{file_path}'.")

        # Only prompt if the script is running interactively
        if sys.stdin.isatty():
            user_input = input("Enter a topic to compare, or press Enter to pick randomly:\n").strip()
            if user_input:
                return user_input

        # Otherwise, or if user presses Enter, return random topic
        return random.choice(topics)

    except FileNotFoundError:
        safe_print(f"[X] The file {file_path} was not found.")
        return None
    except Exception as e:
        safe_print(f"[X] An error occurred while reading {file_path}: {e}")
        return None
