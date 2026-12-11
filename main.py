import os

TEXT = "You came all that way in 1969, left footprints in my dust, and never came back; I kept the porch light on anyway."
assert 1 <= len(TEXT) <= 140


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
