import os

LINE = "★☆☆☆☆ He hoards 99 elixirs 'for the final boss,' died 14 times to the first boss, and still won't use one. I'm not his hero, I'm his storage unit with a sword."


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
