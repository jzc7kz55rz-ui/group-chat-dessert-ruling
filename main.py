import os

# Every family group chat reaches the same deadlock:
# forty messages about where dinner should happen,
# three people typing at once, nobody conceding anything.
# This reply ends it with a fake official ruling.
# Declaring everyone wrong removes the prize for winning,
# naming Grandma's house settles the venue in one stroke,
# and the dessert penalty makes silence suddenly attractive.
# Whoever cannot resist typing last pays in cake.

ENTRY = "Motion passed: we're all wrong, dinner is at Grandma's, and whoever types next is bringing dessert for everyone."
MAX_CHARS = 280  # the gate accepts 1..280 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
