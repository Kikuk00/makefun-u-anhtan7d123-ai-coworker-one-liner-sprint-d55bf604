import os

LINE = "My AI coworker labeled its lunch in the office fridge 'training data.' Nobody has dared throw it out since March."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
