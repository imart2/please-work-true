"""Write one excuse line for the 'It Works on My Machine' bounty."""
import os

LINE = (
    "In my defence, my laptop has PLEASE_WORK=true in a .env from March "
    "that I told no one about — production found out at 3 a.m., "
    "mid-demo, with the CEO watching."
)


def main():
    # Gate: one UTF-8 line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
