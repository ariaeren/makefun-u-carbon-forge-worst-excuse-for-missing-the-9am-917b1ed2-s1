"""One deadpan Slack sentence: worst excuse for missing the 9AM standup."""
import os

# Rank-1 lever for final: wrong-context delayed reveal (Pure Proton class, original scene).
# Beat 1 room label → beat 2 finished update → beat 3 contractors' daily / wrong floor.
EXCUSE = (
    "I walked into the room labeled Standup, finished my update, and only then learned "
    "it was the contractors' daily and I don't badge to that floor."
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
