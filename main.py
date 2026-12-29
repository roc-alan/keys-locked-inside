import os

SENTENCE = (
    "In our defense, you hung us on the hook by the door like spare change, "
    "so we staged a tiny lock-in to see how long you would knock before "
    "calling the locksmith you swore you would never need."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
