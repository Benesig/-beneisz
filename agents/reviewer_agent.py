
import json
import ollama

from config.settings import MODEL_NAME


def review_story(story):

    system_prompt = """
You are a professional Thai-language story critic.

Evaluate short horror stories objectively.

Focus on:
- Natural Thai language
- Grammar
- Story coherence
- Character consistency
- Opening hook
- Suspense
- Plot twist

Identify specific problems.
Do not rewrite the story.
"""

    story_text = json.dumps(
        story,
        ensure_ascii=False,
        indent=2
    )

    user_prompt = f"""
Review the following story:

{story_text}

Provide specific criticism and suggestions
for improving the story.

Write your feedback in English.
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
        options={
            "temperature": 0.2
        }
    )

    return response["message"]["content"]
