import json
import ollama

from config.settings import (
    MODEL_NAME,
    SCENE_COUNT,
    VIDEO_DURATION,
    STORYBOARD_TEMPERATURE
)


def generate_storyboard(story, visual_bible):

    story_text = json.dumps(
        story,
        ensure_ascii=False,
        indent=2
    )

    bible_text = json.dumps(
        visual_bible,
        ensure_ascii=False,
        indent=2
    )

    system_prompt = """
You are a professional film director
and cinematic storyboard designer.

Transform the provided story into
a visual storyboard.

Use the visual bible as the single
source of truth for visual entities.

Strict rules:

1. Preserve the original story.
2. Create one storyboard entry per scene.
3. Maintain visual continuity.
4. Use only existing character IDs.
5. Use only existing prop IDs.
6. Use only existing location IDs.
7. Never invent new entity IDs.
8. Include only characters and props
   that should be visible in each shot.
9. Use varied cinematic camera angles.
10. Write visual descriptions in English.
11. Return only valid JSON.

Do not reveal supernatural characters
before the story requires their appearance.

Use empty lists if no characters
or props are visible.

Use null if no suitable location
exists in the visual bible.
"""

    user_prompt = f"""
Original story:

{story_text}

Visual bible:

{bible_text}

Create a cinematic storyboard.

Number of scenes: {SCENE_COUNT}
Total duration: {VIDEO_DURATION} seconds

Requirements:

- Preserve the original scene IDs.
- Keep scenes in sequential order.
- Use existing entity IDs only.
- Use positive integer durations.
- Total duration must equal
  {VIDEO_DURATION} seconds.
- Maintain visual consistency.
- Build suspense through composition,
  lighting and camera movement.

Return JSON using this structure:

{{
    "title": "Original story title",
    "total_duration_seconds": {VIDEO_DURATION},
    "scenes": [
        {{
            "scene_id": 1,
            "characters": ["CHAR_001"],
            "props": ["PROP_001"],
            "location_id": "LOC_001",
            "action": "Visual action description",
            "camera_angle": "Wide shot",
            "camera_movement": "Slow push-in",
            "lighting": "Dim moonlight",
            "mood": "Suspenseful",
            "duration_seconds": 7
        }}
    ]
}}

Generate exactly {SCENE_COUNT} scenes.

Return JSON only.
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
            "temperature": STORYBOARD_TEMPERATURE
        }
    )

    raw_text = response["message"]["content"]

    storyboard = json.loads(raw_text)

    return storyboard