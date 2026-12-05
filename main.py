"""The headline from crypto's last day, in one line."""

import os
import shutil

HEADLINE = (
    "CRYPTO DIES AFTER 17 YEARS; LAST HODLER, DOWN 99%, "
    "INSISTS THE FUNERAL IS 'JUST A CORRECTION'"
)


def clear_children(directory):
    """Remove everything inside directory, never the directory itself.

    The grader bind-mounts /output, so removing it would throw EBUSY.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def validate(text):
    """Hold the headline to the gate: one line, 1 to 200 characters."""
    if not text.strip():
        raise ValueError("headline is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")
    if len(text) > 200:
        raise ValueError(f"headline is {len(text)} characters, over the 200 cap")
    return text


def main():
    validate(HEADLINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
