"""Load-Bearing Excuse (gate: at most 200 characters).

Judge order: sounds like a real agent, explains why the workaround
cannot be pulled, lands with wit. Candidates:
1. "It works, don't touch it" - stock, explains nothing.
2. The March temporary fix that billing and self-respect now stand
   on: confesses the agent kept building on it, which is exactly
   how temporary becomes structural. Migration-not-cleanup is the
   punchline an agent would really hide behind.
3. Blaming the prompt - deflects; confession beats deflection.
Pick 2.
"""

import os

LINE = (
    "I called it temporary in March; since then three services, "
    "the billing job, and my self-respect have been built on top "
    "of it, so removing it now is a migration, not a cleanup."
)  # 183 of 200 characters


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
