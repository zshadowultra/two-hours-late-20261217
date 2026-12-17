"""Entry for make.fun bounty u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3."""
import os

ENTRY = 'Sorry boss, just woke up — my phone hit 100% and my body treated it as a software update. Running in now, two hours late.'


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
