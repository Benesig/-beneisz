import json
from pathlib import Path

from agents.character_agent import generate_characters
from agents.storyboard_agent import generate_storyboard

from utils.validator import validate_story
from utils.duration_controller import normalize_durations
from utils.storyboard_validator import validate_storyboard
from utils.prompt_builder import build_image_prompts


def save_json(data, file_path):

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4
        )


def run_visual_pipeline(story, run_dir):

    validate_story(story)

    run_dir = Path(run_dir)

    run_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    print("\n" + "=" * 50)
    print("VISUAL PIPELINE")
    print("=" * 50)

    # Step 1: Character Designer

    print("\n[1/5] Generating visual bible...")

    visual_bible = generate_characters(story)

    save_json(
        visual_bible,
        run_dir / "visual_bible.json"
    )

    # Step 2: Storyboard Agent

    print("\n[2/5] Generating storyboard...")

    storyboard = generate_storyboard(
        story,
        visual_bible
    )

    save_json(
        storyboard,
        run_dir / "storyboard_raw.json"
    )

    # Step 3: Duration Controller

    print("\n[3/5] Normalizing durations...")

    normalized_storyboard = normalize_durations(
        storyboard
    )

    save_json(
        normalized_storyboard,
        run_dir / "storyboard_normalized.json"
    )

    # Step 4: Storyboard Validator

    print("\n[4/5] Validating storyboard...")

    validate_storyboard(
        normalized_storyboard,
        visual_bible
    )

    print("Structural validation: PASS")

    # Step 5: Prompt Builder

    print("\n[5/5] Building image prompts...")

    image_prompts = build_image_prompts(
        normalized_storyboard,
        visual_bible
    )

    save_json(
        image_prompts,
        run_dir / "image_prompts.json"
    )

    summary = {
        "title": story["title"],
        "status": "VISUAL_REVIEW_REQUIRED",
        "structural_validation": "PASS",
        "characters": len(
            visual_bible["characters"]
        ),
        "props": len(
            visual_bible["props"]
        ),
        "locations": len(
            visual_bible["locations"]
        ),
        "scenes": len(
            image_prompts["scenes"]
        ),
        "duration_seconds": image_prompts[
            "total_duration_seconds"
        ],
        "visual_approved": False
    }

    save_json(
        summary,
        run_dir / "visual_summary.json"
    )

    print("\n" + "=" * 50)
    print("VISUAL PIPELINE REPORT")
    print("=" * 50)

    print(json.dumps(
        summary,
        ensure_ascii=False,
        indent=4
    ))

    return summary