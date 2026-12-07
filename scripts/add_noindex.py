from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
META_TAG = '<meta name="robots" content="noindex, nofollow">'


def main() -> None:
    updated = 0
    skipped = 0

    for path in ROOT_DIR.rglob("*.html"):
        if path.name == "index.html" or path.name.startswith("google"):
            skipped += 1
            continue

        text = path.read_text(encoding="utf-8")
        if META_TAG in text:
            skipped += 1
            continue

        path.write_text(META_TAG + "\n\n" + text.lstrip("\r\n"), encoding="utf-8")
        updated += 1

    print(f"Updated: {updated}, Skipped: {skipped}")


if __name__ == "__main__":
    main()

