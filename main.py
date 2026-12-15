"""The 5 A.M. Alarm Clock Text-Off — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 140 characters).

The alarm as a texting friend who remembers who you were at 11 p.m. 'Optimistic era' names the nightly delusion in two words, 'I just ring them' twists the cliche, and 'legend' is the mock-encouragement only a 5 a.m. text would dare.
"""
import os

# Why this alarm text is built the way it is:
# - The clock speaks like a friend who was there last
#   night when the optimistic alarm got set.
# - Optimistic era names that nightly delusion in two
#   words everyone instantly recognises.
# - I just ring them twists the rules cliche so the
#   clock dodges all responsibility.
# - Calling the sleeper legend is mock encouragement,
#   the only tone a 5 a.m. text can get away with.
# - It stays under the gate with room to spare, like
#   a real text, not a speech.
LINE = "It's 5 a.m. You set me during your optimistic era last night. I don't make the rules, I just ring them. Get up, legend."
# Gate from the competition rules: entry.txt, 1-140 characters, UTF-8.
GATE = 140


def write_entry(line, out_dir):
    """Validate the alarm's text against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 140-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
