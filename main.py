import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")
    size = os.path.getsize(source)
    if size == 0 or size > 1048576:
        raise SystemExit("picture size outside the gate")
    with open(source, "rb") as handle:
        magic = handle.read(2)
    if magic != b"\xff\xd8":
        raise SystemExit("picture is not a JPEG")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
