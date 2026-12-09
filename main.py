"""Best Excuse Wins — one-line excuse writer.

The judge is a comedy editor weighing, in order: on-subject, sounds like
a real excuse said out loud with a specific voice and detail, surprise /
understatement / sharp turn over stock phrases and obvious puns, lands on
first reading, tight. Stock excuses (dead Wi-Fi, dead alarm, traffic, the
dog) are what the whole field will write, so this entry goes for one
concrete, visual mishap with a deadpan turn: the work was done, then a
tiny everyday tool quietly destroyed it in the most useless way possible.
"""

import os

ENTRY = "I finished on time, but autocorrect turned the whole report into a soup recipe."

# Gate (competition.yaml): /output/entry.txt is UTF-8 text of 1 to 140
# characters, not only white space, exactly one sentence.
MAX_CHARS = 140


def self_check(line: str) -> None:
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line.strip(), "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is {MAX_CHARS}"
    assert line.count(".") == 1 and line.endswith("."), "entry must be one sentence"
    # Blacklist: the stock excuses the judge has read a thousand times.
    # ("deadline" itself is fine; it is the subject, not the excuse.)
    banned = ("wi-fi", "wifi", "alarm", "traffic", "dog ate", "laptop died",
              "power cut", "internet died", "my computer crashed")
    lowered = line.lower()
    for phrase in banned:
        assert phrase not in lowered, f"stock excuse phrase in entry: {phrase}"


def main() -> None:
    self_check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
