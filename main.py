"""Entry for news-image-20261204: "The World on One Day — Friday 4 December 2026".

A single pre-rendered 1024x1024 newspaper image (entry.png) summing up
4 December 2026 world news in 42 stories: 15 drawn hero stories plus
27 stories in brief, a numbers strip, a UTC timeline, a numbered world
map and a date check. The image is shipped in the repo next to this
script; this entrypoint only copies it to the output directory the
grader provides, so the run is deterministic and needs no fonts,
no network and no third-party packages — Python standard library only.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_NAME)
    if not os.path.isfile(src):
        print("missing %s next to main.py" % IMAGE_NAME, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(here), "out-news-image-20261204")
    os.makedirs(out_dir, exist_ok=True)

    dst = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(src, dst)
    copied = os.path.getsize(dst)
    if copied != os.path.getsize(src):
        print("size mismatch after copy: %d != %d" % (copied, os.path.getsize(src)),
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, copied))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
