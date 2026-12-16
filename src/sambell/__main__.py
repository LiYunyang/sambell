"""Command-line entry point for locating Sambell skills."""

from argparse import ArgumentParser

from . import skills_path


def main() -> None:
    parser = ArgumentParser(
        description="Print the Sambell skill directory. Read the SKILL.md descriptions to select a workflow."
    )
    parser.parse_args()
    print(skills_path())


if __name__ == "__main__":
    main()
