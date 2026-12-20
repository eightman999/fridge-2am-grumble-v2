import os

TEXT = "It is 2 AM. You opened me for the fourth time tonight. The leftovers have seen things. We need to talk about boundaries."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
