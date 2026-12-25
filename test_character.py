import json
from pathlib import Path

from agents.character_agent import generate_characters


def main():

    print("=" * 50)
    print("CHARACTER DESIGNER TEST")
    print("=" * 50)

    file_path = Path(
        "outputs/20261214_123322_162876/best_draft.json"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Story file not found: {file_path}"
        )

    with open(file_path, "r", encoding="utf-8") as file:

        story = json.load(file)

    print(f"\nStory: {story['title']}")
    print("\nGenerating character bible...")

    characters = generate_characters(story)

    output_path = Path("outputs/characters_test.json")

    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            characters,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("\n" + "=" * 50)
    print("CHARACTER REPORT")
    print("=" * 50)

    print(
        json.dumps(
            characters,
            ensure_ascii=False,
            indent=2
        )
    )

    print(f"\nSaved to: {output_path}")


if __name__ == "__main__":
    main()