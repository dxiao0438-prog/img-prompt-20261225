import os

TEXT = (
    "Eye-level phone photo of your subject, left window light, plain wall, "
    "one fingerprint smudge on the nearest surface\n"
    "one fingerprint smudge"
)


def main():
    assert 1 <= len(TEXT) <= 140
    assert TEXT.count("\n") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
