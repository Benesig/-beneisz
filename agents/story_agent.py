
import json
import ollama

from utils.validator import validate_story

from config.settings import (
    MODEL_NAME,
    STORY_LANGUAGE,
    STORY_GENRE,
    VIDEO_DURATION,
    SCENE_COUNT,
    TEMPERATURE
)


def generate_story(topic=None):

    if topic is None:
        topic = "Invent an original and interesting horror story."

    system_prompt = """
You are a professional short-form video screenwriter.

Write coherent, original and engaging stories.
Use natural Thai for all narration.
Avoid awkward translations and repeated sentences.
Maintain consistent characters and locations.
Return only valid JSON.
"""

    user_prompt = f"""
Create a short storytelling video.

Topic: {topic}
Genre: {STORY_GENRE}
Narration language: {STORY_LANGUAGE}
Target duration: {VIDEO_DURATION} seconds
Number of scenes: {SCENE_COUNT}

Requirements:
1. Start with a strong hook.
2. Develop a logical and coherent story.
3. Build suspense gradually.
4. End with a meaningful plot twist.
5. Keep narration concise and natural.
6. Write image prompts in English.
7. Maintain consistent character appearance.

Return JSON in this structure:

{{
    "title": "Story title in Thai",
    "genre": "{STORY_GENRE}",
    "scenes": [
        {{
            "scene_id": 1,
            "narration": "Natural Thai narration",
            "image_prompt": "Detailed cinematic image prompt"
        }}
    ]
}}

Generate exactly {SCENE_COUNT} scenes.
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
            "temperature": TEMPERATURE
        }
    )

    raw_text = response["message"]["content"]

    story = json.loads(raw_text)

    if not isinstance(story, dict):
        raise ValueError("Story must be a JSON object.")

    if not isinstance(story.get("title"), str):
        raise ValueError("Missing or invalid story title.")

    scenes = story.get("scenes")

    if not isinstance(scenes, list):
        raise ValueError("Scenes must be a list.")

    if len(scenes) != SCENE_COUNT:
        raise ValueError("Incorrect number of scenes.")

    for index, scene in enumerate(scenes, start=1):
           validate_story(story)

    return story

