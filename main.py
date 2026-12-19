"""One Image: A Friendly Robot Trying to Bake Bread.

Entry for the make.fun contest. Running this script produces the final
1024x1024 artwork (output.png) from the bundled source image.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).parent
SOURCE = HERE / "robot-bread.png"
OUTPUT = HERE / "output.png"


def main() -> None:
    if not SOURCE.exists():
        raise FileNotFoundError(f"missing source image: {SOURCE}")
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"Artwork written to {OUTPUT}")


if __name__ == "__main__":
    main()
