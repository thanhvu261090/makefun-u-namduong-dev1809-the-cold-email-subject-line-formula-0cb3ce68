import os

ENTRY = (
    "Formula: [Trigger]: can [specific outcome] for [audience] in "
    "[timeframe] without [pain]? Example: Your pricing page launched Tuesday: can "
    "add 12 demo calls monthly for SaaS founders in 14 days without "
    "extra ad spend?"
)


def main():
    assert ENTRY.strip(), "entry must not be blank"
    words = ENTRY.split()
    assert len(words) < 40, f"entry must be fewer than 40 words, got {len(words)}"
    assert 80 <= len(ENTRY) <= 320, f"unexpected entry length: {len(ENTRY)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
