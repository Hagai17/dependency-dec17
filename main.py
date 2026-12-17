"""Write the one-line entry for the "Just One More Dependency" bounty.

The program is deliberately dependency-free: it creates the output
directory and writes a single UTF-8 line to /output/entry.txt.
"""

from pathlib import Path

# Why the joke works: the speaker treats dependency bloat as a
# competition worth winning. The helper is supposedly "tiny", yet
# the install folder has already ballooned past the model weights
# that were meant to be the heavy part of the project. The punchline
# flips embarrassment into stubborn pride — instead of trimming the
# tree, they would rather keep feeding it than admit defeat.
LINE = (
    "Just one more tiny helper: my 1.4 GB node_modules just outgrew "
    "my model weights, and I refuse to lose that race."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
