
import json

from datetime import datetime

from agents.story_agent import generate_story
from agents.reviewer_agent import review_story
from agents.editor_agent import edit_story

from config.settings import OUTPUT_DIR

from utils.validator import validate_story
from utils.retry_controller import improve_until_pass

from pipelines.visual_pipeline import run_visual_pipeline


def save_json(data, file_path):

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4
        )


def main():

    print("=" * 50)
    print("AI STORY STUDIO V4")
    print("=" * 50)

    run_dir = None

    try:

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        run_dir = OUTPUT_DIR / timestamp

        run_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        # Step 1: Story Generation

        print("\n[1/6] Generating story...")

        story = generate_story()

        validate_story(story)

        save_json(
            story,
            run_dir / "original_story.json"
        )

        # Step 2: Story Review

        print("\n[2/6] Reviewing story...")

        feedback = review_story(story)

        (run_dir / "review.txt").write_text(
            feedback,
            encoding="utf-8"
        )

        # Step 3: Story Editing

        print("\n[3/6] Editing story...")

        edited_story = edit_story(
            story,
            feedback
        )

        validate_story(edited_story)

        save_json(
            edited_story,
            run_dir / "edited_story.json"
        )

        # Step 4: Quality Control

        print("\n[4/6] Running quality control...")

        result = improve_until_pass(
            edited_story
        )

        best_story = result["story"]

        save_json(
            result["quality"],
            run_dir / "quality_report.json"
        )

        save_json(
            result["history"],
            run_dir / "retry_history.json"
        )

        summary = {
            "title": best_story["title"],
            "story_quality_score": result["quality"]["score"],
            "best_attempt": result["best_attempt"],
            "story_quality_passed": result["success"],
            "visual_pipeline_completed": False,
            "visual_approved": False
        }

        # Step 5: Quality Gate

        print("\n[5/6] Checking quality gate...")

        if not result["success"]:

            save_json(
                best_story,
                run_dir / "best_draft.json"
            )

            summary["status"] = "REVIEW_REQUIRED"

            save_json(
                summary,
                run_dir / "run_summary.json"
            )

            print("Story quality gate: FAIL")
            print("Visual pipeline skipped.")
            print(f"Saved to: {run_dir}")

            return 2

        save_json(
            best_story,
            run_dir / "final_story.json"
        )

        summary["status"] = "STORY_GATE_PASSED"

        save_json(
            summary,
            run_dir / "run_summary.json"
        )

        print("Story quality gate: PASS")

        # Step 6: Visual Pipeline

        print("\n[6/6] Running visual pipeline...")

        visual_result = run_visual_pipeline(
            best_story,
            run_dir
        )

        summary["visual_pipeline_completed"] = True

        summary["visual_result"] = visual_result

        summary["status"] = "VISUAL_REVIEW_REQUIRED"

        save_json(
            summary,
            run_dir / "run_summary.json"
        )

        print("\n" + "=" * 50)
        print("FINAL REPORT")
        print("=" * 50)

        print(json.dumps(
            summary,
            ensure_ascii=False,
            indent=4
        ))

        print(f"\nSaved to: {run_dir}")

        return 0

    except Exception as error:

        print(f"\nPipeline Error: {error}")

        if run_dir is not None and run_dir.exists():

            (run_dir / "error.txt").write_text(
                str(error),
                encoding="utf-8"
            )

            save_json(
                {
                    "status": "ERROR",
                    "error": str(error)
                },
                run_dir / "error_summary.json"
            )

        return 1


if __name__ == "__main__":

    raise SystemExit(main())