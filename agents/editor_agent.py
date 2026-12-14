
import json
import ollama

from config.settings import (
    MODEL_NAME,
    SCENE_COUNT
)


def edit_story(story, feedback):

    story_text = json.dumps(
        story,
        ensure_ascii=False,
        indent=2
    )

    system_prompt = """
You are a professional Thai horror story editor.

Rewrite stories using natural spoken Thai.

Avoid unnatural translations.
Avoid repetitive words.
Maintain logical story progression.
Create an effective plot twist.

Return only valid JSON.
"""

    user_prompt = f"""
Original story:

{story_text}

Reviewer feedback:

{feedback}

Rewrite and improve the story.

Requirements:
- Exactly {SCENE_COUNT} scenes
- Natural Thai narration
- Strong opening hook
- Logical progression
- Surprising but logical ending
- English image prompts
- Keep the original JSON structure
- Keep scene_id in sequential order
- Target narration duration: 60 seconds
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        format="json",
        options={
            "temperature": 0.4
        }
    )

    edited_story = json.loads(
        response["message"]["content"]
    )

    return edited_story
