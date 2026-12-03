"""Emit one deadpan Slack excuse for missing the 9AM standup."""
import os

# Circular bureaucracy: security needs the manager who is inside the standup.
# Mundane detail + understatement; no punchline. Same class as R1 #1, original words.
EXCUSE = (
    "Security won't let me upstairs until my manager confirms I still work here, "
    "and he's the one running standup, so I'm still in the lobby."
)


def main() -> None:
    # Grader mounts /output root-owned; write entry.txt only, never chmod the mount.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
