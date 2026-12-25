import json
from pathlib import Path

from utils.duration_controller import normalize_durations


def main():

    input_path = Path("outputs/storyboard_test.json")

    with open(input_path, "r", encoding="utf-8") as file:
        storyboard = json.load(file)

    original = [
        scene["duration_seconds"]
        for scene in storyboard["scenes"]
    ]

    result = normalize_durations(storyboard)

    normalized = [
        scene["duration_seconds"]
        for scene in result["scenes"]
    ]

    print("=" * 50)
    print("DURATION CONTROLLER TEST")
    print("=" * 50)

    for i, (before, after) in enumerate(
        zip(original, normalized),
        start=1
    ):
        print(f"Scene {i}: {before}s -> {after}s")

    print(f"\nOriginal Duration: {sum(original)}s")
    print(f"Normalized Duration: {sum(normalized)}s")

    assert sum(normalized) == 60

    assert all(d > 0 for d in normalized)

    assert len(original) == len(normalized)

    assert [
        s["duration_seconds"]
        for s in storyboard["scenes"]
    ] == original

    print("\nAll checks passed!")

    output_path = Path(
        "outputs/storyboard_normalized.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            result,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()