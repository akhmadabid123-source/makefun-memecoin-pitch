"""One-line memecoin pitch (make.fun program/v1 entry)."""

import os

LINE = "KetchupCoin: nothing comes out for a year, then all of it comes out at once — that's the vesting schedule."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
