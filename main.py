"""2030 world prediction entry: writes the line to /output/entry.txt."""
import os

LINE = (
    "In 2030, everything will be a subscription, including the chair "
    "you're sitting on, which will pause if your payment fails."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
