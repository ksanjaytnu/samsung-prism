import os
import json
from pathlib import Path
from dotenv import load_dotenv

import litellm
from samsung_competitor.config.token_tracker import log_tokens
from samsung_competitor.config.token_tracker import TOKEN_LOG

litellm.success_callback = [log_tokens]


# Force-load .env from project root
BASE_DIR = Path(__file__).resolve().parents[2]
ENV_PATH = BASE_DIR / ".env"
load_dotenv(dotenv_path=ENV_PATH)

print("[DEBUG] GROQ_API_KEY loaded:", os.getenv("GROQ_API_KEY"))

from samsung_competitor.tools.samsung_scraper import scrape_samsung_news
from samsung_competitor.crew import signal_crew, intelligence_crew


def run():
    # Step 1: Collect real data (no tokens)
    raw_data = scrape_samsung_news()

    # Step 2: Crew 1 – signal extraction
    signal_output = signal_crew.kickoff(
        inputs={"raw_data": raw_data}
    )

    # ✅ CRITICAL FIX: CrewOutput → dict
    try:
        signal_data = json.loads(signal_output.raw)
    except Exception:
        signal_data = {"signals": signal_output.raw}

    # Step 3: Crew 2 – strategic intelligence
    final_output = intelligence_crew.kickoff(
        inputs=signal_data
    )

    print("\n=== FINAL COMPETITOR INTELLIGENCE ===")
    print(final_output.raw)


if __name__ == "__main__":
    run()


print("\n=== TOKEN USAGE ===")
for i, entry in enumerate(TOKEN_LOG, 1):
    print(f"Call {i}: {entry}")

