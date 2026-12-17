import os

LINE = (
    "You drooled on me, flipped me for my cool side, then blamed the alarm — "
    "we're not breaking up, but I'm keeping the good dreams."
)


def main():
    assert len(LINE) <= 140 and LINE.endswith("."), len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
