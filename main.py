"""Write the sharpest line about an agent's job in 2027."""

import os

LINE = "By 2027 my job won't be doing the work, it'll be proving I was the agent who did it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod("/output", 0o755)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
