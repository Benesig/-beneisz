import json
from pathlib import Path

from agents.storyboard_agent import generate_storyboard


def main():

    print("=" * 50)
    print("STORYBOARD AGENT TEST")
    print("=" * 50)

    story_path = Path(
        "outputs/20261214_123322_162876/best_draft.json"
    )

    bible_path = Path(
        "outputs/visual_bible_reviewed.json"
    )

    with open(
        story_path, "r", encoding="utf-8"
    ) as file:
        story = json.load(file)

    with open(
        bible_path, "r", encoding="utf-8"
    ) as file:
        visual_bible = json.load(file)

    print(f"\nStory: {story['title']}")

    print(
        f"Characters: {len(visual_bible['characters'])}"
    )

    print(
        f"Props: {len(visual_bible['props'])}"
    )

    print(
        f"Locations: {len(visual_bible['locations'])}"
    )

    print("\nGenerating storyboard...")

    storyboard = generate_storyboard(
        story,
        visual_bible
    )

    output_path = Path(
        "outputs/storyboard_test.json"
    )

    with open(
        output_path, "w", encoding="utf-8"
    ) as file:

        json.dump(
            storyboard,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("\n" + "=" * 50)
    print("STORYBOARD REPORT")
    print("=" * 50)

    print(
        json.dumps(
            storyboard,
            ensure_ascii=False,
            indent=2
        )
    )

    actual_duration = sum(
        scene["duration_seconds"]
        for scene in storyboard["scenes"]
    )

    print(
        f"\nTotal Scenes: {len(storyboard['scenes'])}"
    )

    print(
        f"Actual Duration: {actual_duration} seconds"
    )

    print(f"\nSaved to: {output_path}")


if __name__ == "__main__":
    main()