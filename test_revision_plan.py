import json

from pathlib import Path

from utils.quality_checker import (
    create_revision_plan
)


def main():

    story_path = Path(
        "outputs/20261217_214514_240408/best_draft.json"
    )

    story = json.loads(
        story_path.read_text(encoding="utf-8")
    )

    plan = create_revision_plan(story)

    print("=" * 50)
    print("TARGETED REVISION PLAN")
    print("=" * 50)

    print(f"Story: {story['title']}")

    print(
        f"Target Scenes: {plan['target_scenes']}"
    )

    print(
        f"Total Target Scenes: "
        f"{plan['total_target_scenes']}"
    )

    print("\nDetected Issues:")

    for issue in plan["issues"]:

        print(f"\nPhrase: {issue['phrase']}")
        print(f"Found in: {issue['scene_ids']}")
        print(f"Keep: {issue['keep_scene']}")
        print(f"Revise: {issue['revise_scenes']}")

    output_path = Path(
        "outputs/revision_plan.json"
    )

    output_path.write_text(
        json.dumps(
            plan,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    print(f"\nSaved to: {output_path}")


if __name__ == "__main__":

    main()