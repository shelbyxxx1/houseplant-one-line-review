import os

REVIEW = (
    "My roots get cold coffee; my leaves get the back of a curtain. "
    "I'm not thriving, but I'm awake for all of it."
)


def main() -> None:
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    output_path = os.path.join(output_directory, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
