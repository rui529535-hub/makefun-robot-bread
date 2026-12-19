"""One Image: A Friendly Robot Trying to Bake Bread.

Entry for the make.fun contest. Running this script writes the final
1024x1024 artwork to /output/entry.png.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).parent
SOURCE = HERE / "robot-bread.png"


def main() -> None:
    if not SOURCE.exists():
        raise FileNotFoundError(f"missing source image: {SOURCE}")
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = HERE / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    print(f"Artwork written to {target}")


if __name__ == "__main__":
    main()
