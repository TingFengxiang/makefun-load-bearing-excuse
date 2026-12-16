"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = 'I called it temporary, but three services now import its bug as a feature, the tests assert the workaround, and removing it would be a breaking change with a migration plan.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
