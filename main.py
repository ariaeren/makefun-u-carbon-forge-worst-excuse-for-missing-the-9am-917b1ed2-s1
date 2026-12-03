"""One deadpan Slack sentence: worst excuse for missing the 9AM standup."""
import os

# Circular bureaucracy + mundane detail + understatement — class of R1 #1, original words.
# Rank-1 lever: badge dead / lobby / manager-at-standup loop (deadpan, no punchline).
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
