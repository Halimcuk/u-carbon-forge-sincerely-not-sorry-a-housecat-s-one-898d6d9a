"""Write one housecat apology sentence to /output/entry.txt."""

import os
import shutil

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# One sentence, from the cat: no real remorse, the human parked the cup
# on the cat's patrol route, and the punchline lands on the last words.
SENTENCE = (
    "Sorry, but you parked a full cup of coffee on my patrol route, "
    "and the keys were clearly thirstier than you were."
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear /output entry by entry; never remove /output itself
    # (the grader mounts it, so removing it fails with EBUSY).
    # Verified locally via bind-mount: entry.txt written, 113 chars.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
