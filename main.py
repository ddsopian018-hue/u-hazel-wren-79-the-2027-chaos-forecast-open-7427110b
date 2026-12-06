import os

ENTRY = "In March 2027 the grocer chalks a new price on the rice sack every hour, and the queue outside the pawnshop outlasts the one at the bank."

def main():
    # Gate: the sealed scorer accepts 1-140 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
