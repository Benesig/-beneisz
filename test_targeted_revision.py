import json

from pathlib import Path
from copy import deepcopy

from config.settings import QUALITY_THRESHOLD

from agents.targeted_editor_agent import (
    revise_target_scenes
)

from utils.quality_checker import (
    create_revision_plan,
    evaluate_story_quality
)

from utils.revision_controller import (
    merge_revisions
)


def main():

    run_dir = Path(
        "outputs/20261217_214514_240408"
    )

    story = json.loads(
        (run_dir / "best_draft.json").read_text(
            encoding="utf-8"
        )
    )

    original_snapshot = deepcopy(story)

    before = evaluate_story_quality(
        story,
        threshold=QUALITY_THRESHOLD
    )

    plan = create_revision_plan(story)

    print("=" * 50)
    print("TARGETED REVISION TEST")
    print("=" * 50)

    print(f"Title: {story['title']}")
    print(f"Before Score: {before['score']}")
    print(f"Target Scenes: {plan['target_scenes']}")

    print("\nCalling Targeted Editor...")

    revisions = revise_target_scenes(
        story,
        plan
    )

    (run_dir / "targeted_revisions.json").write_text(
        json.dumps(
            revisions,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    candidate = merge_revisions(
        story,
        revisions,
        plan["target_scenes"]
    )

    after = evaluate_story_quality(
        candidate,
        threshold=QUALITY_THRESHOLD
    )

    print("\nREVISION COMPARISON")

    for original, revised in zip(
        story["scenes"],
        candidate["scenes"]
    ):

        scene_id = original["scene_id"]

        if scene_id in plan["target_scenes"]:

            print(f"\nScene {scene_id}")

            print(
                "Before:",
                original["narration"]
            )

            print(
                "After:",
                revised["narration"]
            )

        else:

            assert original == revised

    assert story == original_snapshot

    print("\nData Integrity: PASS")

    improved = after["score"] > before["score"]

    report = {
        "before_score": before["score"],
        "after_score": after["score"],
        "improved": improved,
        "quality_passed": after["passed"],
        "target_scenes": plan["target_scenes"]
    }

    print("\n" + "=" * 50)
    print("FINAL REPORT")
    print("=" * 50)

    print(json.dumps(
        report,
        ensure_ascii=False,
        indent=4
    ))

    (run_dir / "targeted_candidate.json").write_text(
        json.dumps(
            candidate,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    (run_dir / "targeted_report.json").write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    if improved:

        print("\nCandidate improved.")

    else:

        print("\nKeep original story.")


if __name__ == "__main__":

    main()