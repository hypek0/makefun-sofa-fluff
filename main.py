import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "sofa.png")
    if not os.path.isfile(asset):
        print(f"missing asset: {asset}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(asset, destination)
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
