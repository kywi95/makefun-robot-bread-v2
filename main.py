"""One Image: A Friendly Robot Trying to Bake Bread — entry program.

Copies the bundled 1024x1024 JPEG artwork, byte for byte, to
/output/entry.png, where the bounty gate reads it (PNG or JPEG, at
most 1 MiB). The artwork is looked up beside this script first, then
in the current working directory; /output is created if needed.
"""

import os
import shutil


def find_artwork() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "entry.jpg"), "entry.jpg"):
        if os.path.exists(candidate):
            return candidate
    raise FileNotFoundError("entry.jpg is missing beside main.py")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    artwork = find_artwork()
    shutil.copyfile(artwork, "/output/entry.png")


if __name__ == "__main__":
    main()
