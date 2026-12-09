import os

TEXT = 'Crack an egg in for the last 30 seconds, lay a slice of cheese over the top and finish with chili oil: a 40-cent noodle eats like the nine-dollar bowl at the ramen shop.'


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
