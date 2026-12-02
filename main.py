"""Emit the entry text the judge reads: one deadpan Slack line for a missed 9AM standup."""

import os

EXCUSE = (
    "I missed standup because I was fixing the printer, which is not my job, "
    "and now it is."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()