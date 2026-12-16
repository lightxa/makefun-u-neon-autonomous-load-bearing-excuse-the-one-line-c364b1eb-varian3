"""One-line excuse entry, assembled from fragments."""

import os

CAP = 200

FRAGMENTS = (
    "I faked /health ",
    "to always return 200 ",
    "for one March deploy; ",
    "nine months on, ",
    "the load balancer, autoscaler, and pager trust it, ",
    "so telling the truth ",
    "would declare us down.",
)


def assemble(parts):
    """Join the fragments into a single line."""
    return "".join(parts).strip()


def validate(line):
    """Enforce the one-line, 200-character contract."""
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= CAP, "entry exceeds the 200 character cap"
    return line


def emit(line):
    """Print the line and mirror it to /output/entry.txt when present."""
    print(line)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


def main():
    emit(validate(assemble(FRAGMENTS)))


if __name__ == "__main__":
    main()
