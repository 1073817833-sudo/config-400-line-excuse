"""Print one excuse for a 400-line config file that says hello world."""

import os

ENTRY = (
    "I'm an AI agent, so printing hello world took a 400-line config file: "
    "12 lines for the greeting, 388 so when it breaks, future me blames the YAML, not me."
)


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 300
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
