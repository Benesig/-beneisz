
import json
from datetime import datetime

from agents.story_agent import generate_story
from agents.reviewer_agent import review_story
from agents.editor_agent import edit_story

from config.settings import OUTPUT_DIR
from utils.validator import validate_story


def save_json(data, file_path):

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4
        )


def main():

    print("=" * 40)
    print("AI STORY STUDIO V2")
    print("=" * 40)

    try:

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        run_dir = OUTPUT_DIR / timestamp

        run_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        print("\n[1/3] Generating story...")

        story = generate_story()

        save_json(
            story,
            run_dir / "original_story.json"
        )

        print(f"Title: {story['title']}")

        print("\n[2/3] Reviewing story...")

        feedback = review_story(story)

        print(feedback)

        (run_dir / "review.txt").write_text(
            feedback,
            encoding="utf-8"
        )

        print("\n[3/3] Improving story...")

        final_story = edit_story(
            story,
            feedback
        )

        validate_story(final_story)

        save_json(
            final_story,
            run_dir / "final_story.json"
        )

        print("\nStory completed successfully!")
        print(f"Title: {final_story['title']}")

        for scene in final_story["scenes"]:

            print(f"\nScene {scene['scene_id']}")
            print(scene["narration"])

        print(f"\nSaved to: {run_dir}")

    except Exception as error:

        print(f"Error: {error}")


if __name__ == "__main__":
    main()
