"""Two-hours-late text to the boss: short, panicked, believable."""
from pathlib import Path as P

TEXT = (
    "Sorry boss, just woke up \u2014 my phone charged to 100% overnight "
    "and my body copied it. Running in now, two hours late."
)


def send() -> None:
    # Reads like a real flustered text, not a polished essay.
    assert TEXT.startswith("Sorry boss")
    assert len(TEXT) <= 180
    assert len(TEXT.split()) <= 25
    dest = P("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    send()
