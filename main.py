
import json
from datetime import datetime

from agents.story_agent import generate_story
from agents.reviewer_agent import review_story
from agents.editor_agent import edit_story

from config.settings import OUTPUT_DIR

from utils.validator import validate_story
from utils.retry_controller import improve_until_pass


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
    print("AI STORY STUDIO V3")
    print("=" * 50)

    run_dir = None

    try:

        # Create output directory

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        run_dir = OUTPUT_DIR / timestamp

        run_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        # Stage 1: Generate story

        print("\n[1/5] Generating story...")

        story = generate_story()

        validate_story(story)

        save_json(
            story,
            run_dir / "original_story.json"
        )

        print(f"Title: {story['title']}")

        # Stage 2: Review story

        print("\n[2/5] Reviewing story...")

        feedback = review_story(story)

        (run_dir / "review.txt").write_text(
            feedback,
            encoding="utf-8"
        )

        # Stage 3: Edit story

        print("\n[3/5] Editing story...")

        edited_story = edit_story(
            story,
            feedback
        )

        validate_story(edited_story)

        save_json(
            edited_story,
            run_dir / "edited_story.json"
        )

        # Stage 4: Quality control

        print("\n[4/5] Running quality control...")

        result = improve_until_pass(
            edited_story
        )

        # Stage 5: Save results

        print("\n[5/5] Saving results...")

        best_story = result["story"]

        save_json(
            result["quality"],
            run_dir / "quality_report.json"
        )

        save_json(
            result["history"],
            run_dir / "retry_history.json"
        )

        if result["success"]:

            save_json(
                best_story,
                run_dir / "final_story.json"
            )

            status = "PASS"

        else:

            save_json(
                best_story,
                run_dir / "best_draft.json"
            )

            status = "REVIEW_REQUIRED"

        summary = {
            "title": best_story["title"],
            "status": status,
            "score": result["quality"]["score"],
            "best_attempt": result["best_attempt"],
            "success": result["success"]
        }

        save_json(
            summary,
            run_dir / "run_summary.json"
        )

        # Display final report

        print("\n" + "=" * 50)
        print("FINAL REPORT")
        print("=" * 50)

        print(f"Title: {summary['title']}")
        print(f"Status: {summary['status']}")
        print(f"Score: {summary['score']}/100")
        print(f"Best Attempt: {summary['best_attempt']}")

        for scene in best_story["scenes"]:

            print(f"\nScene {scene['scene_id']}")
            print(scene["narration"])

        print(f"\nSaved to: {run_dir}")

        return 0 if result["success"] else 2

    except Exception as error:

        print(f"\nPipeline Error: {error}")

        if run_dir is not None and run_dir.exists():

            (run_dir / "error.txt").write_text(
                str(error),
                encoding="utf-8"
            )

        return 1


if __name__ == "__main__":
    raise SystemExit(main())