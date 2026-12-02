"""Emit the entry text the judge reads: one deadpan Slack line for a missed 9AM standup."""

import os

EXCUSE = (
    "I missed standup because I was trying to reproduce a bug that only happens "
    "on Dave's laptop, and Dave is on leave."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()