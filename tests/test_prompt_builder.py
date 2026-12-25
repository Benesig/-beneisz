import pytest

from utils.prompt_builder import (
    join_descriptions,
    create_entity_lookup,
    build_character_description,
    build_image_prompts
)


def test_join_descriptions():

    result = join_descriptions(
        "Thai man",
        "Gray hair",
        "Blue shirt"
    )

    assert result == "Thai man, Gray hair, Blue shirt"


def test_ignore_empty_values():

    result = join_descriptions(
        "Thai man",
        None,
        "",
        "   ",
        "Blue shirt"
    )

    assert result == "Thai man, Blue shirt"


def test_entity_lookup():

    entities = [
        {
            "character_id": "CHAR_001",
            "name": "Suchat"
        }
    ]

    result = create_entity_lookup(
        entities,
        "character_id"
    )

    assert result["CHAR_001"]["name"] == "Suchat"


def test_duplicate_entity():

    entities = [
        {"character_id": "CHAR_001"},
        {"character_id": "CHAR_001"}
    ]

    with pytest.raises(ValueError):
        create_entity_lookup(
            entities,
            "character_id"
        )


def test_character_description():

    character = {
        "age": 60,
        "gender": "Male",
        "appearance": {
            "ethnicity": "Thai",
            "hair": "Gray hair"
        },
        "outfit": {
            "top": "White shirt"
        }
    }

    result = build_character_description(character)

    assert "60-year-old" in result
    assert "Gray hair" in result
    assert "White shirt" in result
    assert "None" not in result


def test_build_image_prompts():

    storyboard = {
        "title": "Test Story",
        "scenes": [
            {
                "scene_id": 1,
                "characters": [],
                "props": [],
                "location_id": None,
                "action": "An empty room",
                "camera_angle": "Wide shot",
                "camera_movement": "Static",
                "lighting": "Moonlight",
                "mood": "Eerie",
                "duration_seconds": 60
            }
        ]
    }

    visual_bible = {
        "characters": [],
        "props": [],
        "locations": []
    }

    result = build_image_prompts(
        storyboard,
        visual_bible
    )

    assert len(result["scenes"]) == 1
    assert result["total_duration_seconds"] == 60

    assert "An empty room" in (
        result["scenes"][0]["positive_prompt"]
    )

    assert result["scenes"][0]["negative_prompt"]