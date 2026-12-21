# One short line: the excuse for sleeping through the alarm.
# The lie is that the alarm was attended, just in the wrong
# venue -- a dream, where our hero dealt with it decisively and
# went straight back to bed. The believable detail is the
# heroism; nobody mutters this fully awake.
import os

LINE = (
    "I didn't sleep through my alarm, I attended it in a dream "
    "where I heroically turned it off and went back to bed."
)


def write_entry():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    assert len(LINE) <= 140, "line must fit the 140-char gate"
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The gate caps the line at 140 characters; this one is 112.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
