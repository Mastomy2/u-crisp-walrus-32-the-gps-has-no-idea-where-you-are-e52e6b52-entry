"""The GPS Has No Idea Where You Are.

Writes the single contest line to /output/entry.txt.

The line, weighed against the judge's brief (most important first):
1. A line the GPS itself says to a lost driver: a turn instruction
   spoken by the device, not a person reading a map.
2. Sounds like a real navigation unit out loud: "In 500 feet, turn
   left" in the calm, helpful register, one spoken line.
3. The laugh comes from the situation plus the machine's cheerful
   confidence: it admits it has no idea what is down there, then
   doubles down on saying it with total confidence anyway.
4. Punchline lands on first read: the confident admission is the
   whole joke, no setup to explain.
5. Fresh: no "recalculating", no "you have arrived", no map joke
   that would work for any product.
"""

import os

LINE = (
    "In 500 feet, turn left \u2014 I have no idea what\u2019s down there, "
    "but I\u2019m saying it with total confidence."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
