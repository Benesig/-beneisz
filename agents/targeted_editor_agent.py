import json
import ollama

from config.settings import MODEL_NAME


def revise_target_scenes(story, revision_plan):

    target_scenes = revision_plan["target_scenes"]

    if not target_scenes:
        return {"revisions": []}

    story_text = json.dumps(
        story,
        ensure_ascii=False,
        indent=2
    )

    plan_text = json.dumps(
        revision_plan,
        ensure_ascii=False,
        indent=2
    )

    system_prompt = """
You are a professional native Thai horror story editor.

Your task is to revise only the requested scenes.

Strict rules:

1. Read the entire story for context.
2. Rewrite only the specified target scenes.
3. Remove unnecessary repeated expressions.
4. Use natural spoken Thai.
5. Preserve characters, locations and plot events.
6. Maintain continuity with surrounding scenes.
7. Show fear through actions and atmosphere.
8. Do not introduce unrelated events.
9. Preserve the original scene IDs.
10. Return only valid JSON.

Do not return the entire story.
Do not return scenes outside the target list.
Do not change the main plot or ending.
"""

    user_prompt = f"""
Original story:

{story_text}

Revision plan:

{plan_text}

Target scene IDs:

{target_scenes}

Rewrite the narration of the target scenes.

Keep each narration concise and suitable
for a 60-second short horror video.

Avoid the repeated phrases listed in the plan.

Return this JSON structure:

{{
    "revisions": [
        {{
            "scene_id": 5,
            "narration": "Revised Thai narration"
        }}
    ]
}}

The scene ID above is only an example.
Return exactly the requested target scenes.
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

    raw_text = response["message"]["content"]

    revisions = json.loads(raw_text)

    return revisions