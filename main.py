import os

LINE = (
    "★☆☆☆☆ Fourth packet this week, fork still dirty from Tuesday: "
    "I'm not food anymore, I'm a cry for help with seasoning."
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(path, "rb") as fh:
        raw = fh.read()
    assert raw.decode("utf-8") == LINE + "\n"
    assert raw.count(b"\n") == 1 and not raw.startswith(b"\xef\xbb\xbf")


if __name__ == "__main__":
    main()
