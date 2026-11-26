"""Deliver the pre-rendered make.fun entry without external dependencies."""

import os
import shutil
from pathlib import Path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(Path(__file__).resolve().with_name("entry.png"),
                    os.path.join(output_dir, "entry.png"))


if __name__ == "__main__":
    main()
