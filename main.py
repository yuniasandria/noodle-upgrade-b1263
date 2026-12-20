"""One Packet, One Genius Upgrade: write the single-sentence entry."""

import os

ENTRY = (
    "Toss hot noodles in 2 tablespoons tahini loosened with 3 tablespoons "
    "starchy broth and 1 teaspoon black vinegar, making a silky, nutty, "
    "tangy sauce that clings to every strand."
)


def main():
    out_dir = os.environ.get("ENTRY_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
