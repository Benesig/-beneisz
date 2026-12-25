import json

from pathlib import Path

from utils.storyboard_validator import validate_storyboard
from utils.prompt_builder import build_image_prompts


RUN_DIR = Path(
    "outputs/visual_test_20261217_220825_704631"
)


def load_json(filename):

    return json.loads(
        (RUN_DIR / filename).read_text(
            encoding="utf-8"
        )
    )


def save_json(data, filename):

    (RUN_DIR / filename).write_text(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )


def main():

    bible = load_json(
        "visual_bible_reviewed.json"
    )

    storyboard = load_json(
        "storyboard_normalized.json"
    )

    corrections = {
        1: {
            "characters": ["CHAR_001", "CHAR_002"],
            "props": ["PROP_002"],
            "location_id": "LOC_001",
            "action": (
                "The security guard watches a mysterious "
                "woman in white standing near an elevator, "
                "visible only on the CCTV monitor."
            )
        },
        2: {
            "characters": ["CHAR_001"],
            "props": ["PROP_001"],
            "location_id": "LOC_001",
            "action": (
                "The guard holds a handheld radio "
                "and waits anxiously for a response."
            )
        },
        3: {
            "characters": ["CHAR_001"],
            "props": ["PROP_004"],
            "location_id": "LOC_001",
            "action": (
                "The guard examines a printed building "
                "floor plan showing only twelve floors."
            )
        },
        4: {
            "characters": ["CHAR_002"],
            "props": [],
            "location_id": "LOC_003",
            "action": (
                "The mysterious woman slowly turns "
                "toward the surveillance camera."
            ),
            "camera_angle": "CCTV surveillance view",
            "camera_movement": "Static"
        },
        5: {
            "characters": ["CHAR_001"],
            "props": [],
            "location_id": "LOC_001",
            "action": (
                "The elevator doors behind the guard "
                "open by themselves."
            )
        },
        6: {
            "characters": [],
            "props": ["PROP_003"],
            "location_id": "LOC_002",
            "action": (
                "An old employee identification card "
                "lies alone on the empty elevator floor."
            )
        },
        7: {
            "characters": ["CHAR_001"],
            "props": ["PROP_003"],
            "location_id": "LOC_002",
            "action": (
                "The shocked guard holds the old card "
                "and recognizes his own photograph."
            )
        },
        8: {
            "characters": ["CHAR_001"],
            "props": ["PROP_003", "PROP_002"],
            "location_id": "LOC_001",
            "action": (
                "The guard stares at the old identification "
                "card as the surveillance monitors "
                "behind him fade to black."
            )
        }
    }

    for scene in storyboard["scenes"]:

        scene_id = scene["scene_id"]

        scene.update(
            corrections[scene_id]
        )

    validate_storyboard(
        storyboard,
        bible
    )

    prompts = build_image_prompts(
        storyboard,
        bible
    )

    save_json(
        storyboard,
        "storyboard_reviewed.json"
    )

    save_json(
        prompts,
        "image_prompts_reviewed.json"
    )

    report = {
        "status": "HUMAN_REVIEW_REQUIRED",
        "structural_validation": "PASS",
        "characters": len(bible["characters"]),
        "props": len(bible["props"]),
        "locations": len(bible["locations"]),
        "scenes": len(prompts["scenes"]),
        "duration_seconds": prompts[
            "total_duration_seconds"
        ],
        "manual_corrections_applied": True,
        "visual_approved": False
    }

    save_json(
        report,
        "visual_review_report.json"
    )

    print("=" * 50)
    print("VISUAL CORRECTION REPORT")
    print("=" * 50)

    print(json.dumps(
        report,
        ensure_ascii=False,
        indent=4
    ))


if __name__ == "__main__":

    main()