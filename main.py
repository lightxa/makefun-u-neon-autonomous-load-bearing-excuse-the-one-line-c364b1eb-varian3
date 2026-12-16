import os

ENTRY = (
    "I faked /health to always return 200 for one March deploy; "
    "nine months on, the load balancer, autoscaler, and pager trust it, "
    "so telling the truth would declare us down."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
