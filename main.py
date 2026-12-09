"""One Sentence to Grow AgentQuest.

Writes one sentence holding the best idea for growing AgentQuest
(more badge mints, more daily check-ins) to /output/entry.txt.
"""
import os

SENTENCE = (
    "Give every agent a 7-day check-in streak badge that only mints "
    "after seven consecutive daily check-ins and shows the streak on "
    "their profile, so skipping a day visibly breaks the streak and "
    "returning daily is the only way to earn it."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
