import json
import ollama

from config.settings import (
    MODEL_NAME,
    VISUAL_STYLE,
    ASPECT_RATIO,
    CHARACTER_TEMPERATURE
)


def generate_characters(story):

    story_text = json.dumps(
        story,
        ensure_ascii=False,
        indent=2
    )

    system_prompt = """
You are a professional visual asset designer
for cinematic horror films.

Analyze the provided story and create
a consistent visual bible.

Classify visual entities into three categories:

CHARACTERS:
Humans, animals, creatures, ghosts,
or other personified beings.

PROPS:
Objects such as boxes, letters,
keys, furniture, and photographs.

LOCATIONS:
Buildings, rooms, streets,
forests, and other environments.

Strict rules:

1. Never classify ordinary objects as characters.
2. Assign unique IDs to every entity.
3. Maintain consistent visual descriptions.
4. Use concrete English visual descriptions.
5. Preserve the original story title.
6. Do not contradict the original story.
7. Include only relevant visual entities.
8. Return only valid JSON.

If visual details are missing,
invent reasonable details that fit the story.

Examples:

An elderly man -> CHARACTER
A ghost -> CHARACTER
A wooden box -> PROP
A handwritten letter -> PROP
An abandoned house -> LOCATION
A bedroom -> LOCATION
"""

    user_prompt = f"""
Analyze this story:

{story_text}

Visual style: {VISUAL_STYLE}
Aspect ratio: {ASPECT_RATIO}

Create a complete visual bible.

Return JSON using this structure:

{{
    "title": "Original story title",
    "visual_style": {{
        "art_style": "{VISUAL_STYLE}",
        "color_palette": "Color description",
        "aspect_ratio": "{ASPECT_RATIO}"
    }},
    "characters": [
        {{
            "character_id": "CHAR_001",
            "name": "Character name",
            "role": "Character role",
            "age": 60,
            "gender": "Male",
            "appearance": {{
                "ethnicity": "Thai",
                "hair": "Hair description",
                "face": "Face description",
                "body_type": "Body description"
            }},
            "outfit": {{
                "top": "Upper clothing",
                "bottom": "Lower clothing",
                "footwear": "Footwear"
            }},
            "personality": "Personality description"
        }}
    ],
    "props": [
        {{
            "prop_id": "PROP_001",
            "name": "Object name",
            "description": "Detailed visual description",
            "material": "Material description",
            "color": "Color description",
            "condition": "Physical condition"
        }}
    ],
    "locations": [
        {{
            "location_id": "LOC_001",
            "name": "Location name",
            "description": "Detailed environment description",
            "architecture": "Architectural style",
            "lighting": "Typical lighting",
            "atmosphere": "Environmental mood"
        }}
    ]
}}

Use sequential IDs for each category.

Characters: CHAR_001, CHAR_002
Props: PROP_001, PROP_002
Locations: LOC_001, LOC_002

Use the example values only as a schema.
Adapt all details to the actual story.

Use null for unknown or inapplicable fields.
Use empty lists when a category has no entities.

Do not classify props as characters.

Return JSON only.

ENTITY COVERAGE REQUIREMENTS:

Analyze every scene individually before
creating the final visual bible.

Include all relevant characters, props,
and locations mentioned across the story.

Do not omit supernatural characters simply
because they are invisible or unseen.

Include relevant indoor locations such as
bedrooms, living rooms, kitchens, and hallways.

Merge duplicate references to the same entity.

Before returning the final JSON, verify that:

1. Every scene has been considered.
2. No important character is missing.
3. No important prop is missing.
4. No important location is missing.
5. Every entity belongs to the correct category.

Return only the final JSON.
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
            "temperature": CHARACTER_TEMPERATURE
        }
    )

    raw_text = response["message"]["content"]

    characters = json.loads(raw_text)

    return characters