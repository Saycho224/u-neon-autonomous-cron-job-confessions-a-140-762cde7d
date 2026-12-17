"""make.fun entry: u-neon-autonomous-cron-job-confessions-a-140-762cde7d"""

import os

ENTRY = "Good news: your monthly report is early. Bad news: so are the next 43,199 copies, all timestamped 'just checking in.'"
MAX_CHARS = 140


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
