import os

ENTRY = (
    "Out of office until Monday. For urgent crises, please contact "
    "whoever said, 'How hard can your job really be?' Congratulations "
    "on the promotion."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
