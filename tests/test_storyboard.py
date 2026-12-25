import pytest

from config.settings import SCENE_COUNT, VIDEO_DURATION

from utils.storyboard_validator import validate_storyboard


@pytest.fixture
def visual_bible():

    return {
        "characters": [
            {"character_id": "CHAR_001"}
        ],
        "props": [
            {"prop_id": "PROP_001"}
        ],
        "locations": [
            {"location_id": "LOC_001"}
        ]
    }


@pytest.fixture
def storyboard():

    base, remainder = divmod(
        VIDEO_DURATION,
        SCENE_COUNT
    )

    return {
        "title": "Test Story",
        "total_duration_seconds": VIDEO_DURATION,
        "scenes": [
            {
                "scene_id": i + 1,
                "characters": ["CHAR_001"],
                "props": ["PROP_001"],
                "location_id": "LOC_001",
                "action": "A man walks slowly",
                "camera_angle": "Wide shot",
                "camera_movement": "Slow push-in",
                "lighting": "Moonlight",
                "mood": "Suspenseful",
                "duration_seconds": (
                    base + (1 if i < remainder else 0)
                )
            }
            for i in range(SCENE_COUNT)
        ]
    }


def test_valid_storyboard(storyboard, visual_bible):

    assert validate_storyboard(
        storyboard,
        visual_bible
    ) is True


def test_invalid_character(storyboard, visual_bible):

    storyboard["scenes"][0]["characters"] = [
        "CHAR_999"
    ]

    with pytest.raises(ValueError, match="Unknown character"):
        validate_storyboard(storyboard, visual_bible)


def test_invalid_prop(storyboard, visual_bible):

    storyboard["scenes"][0]["props"] = [
        "PROP_999"
    ]

    with pytest.raises(ValueError, match="Unknown prop"):
        validate_storyboard(storyboard, visual_bible)


def test_invalid_location(storyboard, visual_bible):

    storyboard["scenes"][0]["location_id"] = "LOC_999"

    with pytest.raises(ValueError, match="Unknown location"):
        validate_storyboard(storyboard, visual_bible)


def test_missing_scene(storyboard, visual_bible):

    storyboard["scenes"].pop()

    with pytest.raises(ValueError):
        validate_storyboard(storyboard, visual_bible)


def test_boolean_duration(storyboard, visual_bible):

    storyboard["scenes"][0]["duration_seconds"] = True

    with pytest.raises(ValueError, match="Invalid duration"):
        validate_storyboard(storyboard, visual_bible)


def test_empty_action(storyboard, visual_bible):

    storyboard["scenes"][0]["action"] = "   "

    with pytest.raises(ValueError, match="Invalid action"):
        validate_storyboard(storyboard, visual_bible)


def test_duplicate_entity(storyboard, visual_bible):

    visual_bible["characters"].append(
        {"character_id": "CHAR_001"}
    )

    with pytest.raises(ValueError, match="Duplicate entity ID"):
        validate_storyboard(storyboard, visual_bible)