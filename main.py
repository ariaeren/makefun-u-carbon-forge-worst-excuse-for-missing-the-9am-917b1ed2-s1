"""Emit the entry text the judge reads: one standup excuse line."""
import os

EXCUSE = (
    "Missed 9AM: green-lit a phone hotfix in the elevator. "
    "Build is green. You own the rollback thread until lunch."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
