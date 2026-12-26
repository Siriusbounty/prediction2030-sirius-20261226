"""2030 world prediction entry: writes the line to /output/entry.txt."""
import os

LINE = (
    "By 2030, meetings will have AI summaries and AI action items, plus "
    "one human whose only job is saying 'you are on mute.'"
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
