import os

ENTRY = (
    "★★☆☆☆ Would give one star, but he proudly round-up-saved $4.17 — "
    "then blew it at 2:13 a.m. on a lava lamp while his meditation app "
    "auto-renewed again for $14.99, unopened since March. No tip."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
