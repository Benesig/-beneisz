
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
You are a native Thai horror storyteller
and professional script editor.

Your task is to rewrite short horror stories
for spoken Thai narration.

Strict rules:

1. Rewrite every scene from scratch.
2. Do not copy sentences from the original story.
3. Avoid repetitive emotional reactions.
4. Every scene must introduce a new event,
   action, discovery, or consequence.
5. Use natural conversational Thai.
6. Show fear through actions and atmosphere.
7. Preserve the main plot and logical progression.
8. Keep the ending surprising but meaningful.
9. Return only valid JSON.

Bad narration:
เธอเปิดประตู ทำให้เธอสั่นอย่างหนัก
เธอเห็นเงา ทำให้เธอสั่นอย่างหนัก

Better narration:
ทันทีที่ประตูเปิดออก กลิ่นอับก็ลอยเข้ามา
เงาดำค่อย ๆ เคลื่อนผ่านผนัง ทั้งที่ไม่มีใครอยู่ตรงนั้น

Do not copy the example into your output.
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
