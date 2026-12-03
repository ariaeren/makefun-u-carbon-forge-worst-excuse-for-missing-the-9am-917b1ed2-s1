"""Emit the entry text the judge reads: one deadpan Slack line for a missed 9AM standup.

The judge reads the file contents as the whole entry, so the line ships exactly as written
and stays inside the 280-character intake gate."""

import os

EXCUSE = (
    "My calendar bot moved standup to 9:30 and then declined it on my behalf."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()