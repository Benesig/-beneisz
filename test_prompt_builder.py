import json
from pathlib import Path

from utils.prompt_builder import build_image_prompts


def main():

    print("=" * 50)
    print("IMAGE PROMPT BUILDER TEST")
    print("=" * 50)

    storyboard_path = Path(
        "outputs/storyboard_normalized.json"
    )

    bible_path = Path(
        "outputs/visual_bible_reviewed.json"
    )

    with open(
        storyboard_path, "r", encoding="utf-8"
    ) as file:

        storyboard = json.load(file)

    with open(
        bible_path, "r", encoding="utf-8"
    ) as file:

        visual_bible = json.load(file)

    result = build_image_prompts(
        storyboard,
        visual_bible
    )

    for scene in result["scenes"]:

        print("\n" + "=" * 50)

        print(f"SCENE {scene['scene_id']}")

        print("=" * 50)

        print("\nPositive Prompt:")

        print(scene["positive_prompt"])

        print("\nNegative Prompt:")

        print(scene["negative_prompt"])

        print(
            f"\nDuration: {scene['duration_seconds']}s"
        )

        print(
            f"Aspect Ratio: {scene['aspect_ratio']}"
        )

    output_path = Path(
        "outputs/image_prompts_test.json"
    )

    with open(
        output_path, "w", encoding="utf-8"
    ) as file:

        json.dump(
            result,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("\n" + "=" * 50)
    print("FINAL REPORT")
    print("=" * 50)

    print(
        f"Total Prompts: {len(result['scenes'])}"
    )

    print(
        f"Total Duration: "
        f"{result['total_duration_seconds']}s"
    )

    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()