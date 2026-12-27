"""Entry program: publish the bundled cat-and-sofa image.

The artwork ships next to this script as entry.png. Running the
program copies it to /output/entry.png, creating the output
directory when it does not exist yet.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"bundled image missing: {source}")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    # Copy through a sibling temp file so a reader never sees a
    # half-written entry.png, then make the result world-readable.
    staging = output_dir / ".entry.png.tmp"
    shutil.copyfile(source, staging)
    staging.replace(destination)
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
