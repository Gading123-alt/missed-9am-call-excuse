import os

ENTRY = (
    "Sorry, missed 9 AM \u2014 my 4-year-old hijacked my phone for "
    "Grandma's 90th FaceTime: 'Shh, Dad's in a meeting.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
