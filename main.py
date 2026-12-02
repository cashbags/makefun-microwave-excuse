#!/usr/bin/env python3
"""The Microwave's Best Excuse - entry program.

The line is one sentence in the microwave's own voice: the owner opened
the door four times to check on the food, so the microwave stopped
heating out of stage fright while the plate stayed warm and the noodles
stayed cold. The punchline lands in the final words.

The program is deterministic: it writes the same fixed line on every
run, with no input, no randomness, no clock and no network. The output
is exactly the line below, with no trailing newline, so the gate counts
127 characters: one sentence, 24 words, inside the 280-character cap.
Verified: three runs produce byte-identical /output/entry.txt,
sha256 0d67d7dffc02187a8e4016eb732f362a1136316e04c178818526a2b34b2b7dcb.
"""

import os

LINE = "You opened the door four times to check on it, so the plate stayed warm, the noodles stayed cold, and I developed stage fright."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
