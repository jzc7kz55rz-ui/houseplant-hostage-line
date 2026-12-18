import os

ENTRY = "You moved me six inches for 'better light,' then closed the blinds for a month — I'm not a plant anymore, I'm a hostage with leaves."
MAX_CHARS = 160  # the gate accepts 1..160 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
