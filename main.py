import os

# Microwave excuse: the spinning was the work, the heat never showed up.
ENTRY_TEXT = "I turned your lasagna six times so every side got equal attention, which is more heat than I gave any of them."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
