import os

# Revised: star rating up front like a real Yelp review, then the
# complaint, then the betrayal of the wagging tail as the punchline.
# The last clause is the dog logic: it would happily lose them again.
LINE = (
    "★★★★★ The vet stole two round things I was saving, fitted me "
    "with a cone of shame, and somehow I wagged all the way home. "
    "Would lose them again."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
