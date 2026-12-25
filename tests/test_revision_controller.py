import pytest

from copy import deepcopy

from config.settings import SCENE_COUNT

from utils.revision_controller import (
    validate_revisions,
    merge_revisions
)


@pytest.fixture
def story():

    return {
        "title": "Revision Test",
        "scenes": [
            {
                "scene_id": i + 1,
                "narration": f"Original scene {i + 1}",
                "image_prompt": "Dark room"
            }
            for i in range(SCENE_COUNT)
        ]
    }


def test_valid_revisions():

    revisions = {
        "revisions": [
            {
                "scene_id": 5,
                "narration": "New narration"
            }
        ]
    }

    assert validate_revisions(
        revisions,
        [5]
    ) is True


def test_unexpected_scene():

    revisions = {
        "revisions": [
            {
                "scene_id": 7,
                "narration": "New narration"
            }
        ]
    }

    with pytest.raises(ValueError):

        validate_revisions(revisions, [5])


def test_missing_scene():

    revisions = {
        "revisions": [
            {
                "scene_id": 5,
                "narration": "New narration"
            }
        ]
    }

    with pytest.raises(ValueError):

        validate_revisions(revisions, [5, 6])


def test_duplicate_scene():

    revisions = {
        "revisions": [
            {
                "scene_id": 5,
                "narration": "First"
            },
            {
                "scene_id": 5,
                "narration": "Second"
            }
        ]
    }

    with pytest.raises(ValueError):

        validate_revisions(revisions, [5])


def test_empty_narration():

    revisions = {
        "revisions": [
            {
                "scene_id": 5,
                "narration": ""
            }
        ]
    }

    with pytest.raises(ValueError):

        validate_revisions(revisions, [5])


def test_merge_preserves_original(story):

    snapshot = deepcopy(story)

    revisions = {
        "revisions": [
            {
                "scene_id": 5,
                "narration": "Revised scene"
            }
        ]
    }

    candidate = merge_revisions(
        story,
        revisions,
        [5]
    )

    assert story == snapshot

    assert candidate["scenes"][4]["narration"] == (
        "Revised scene"
    )

    for original, revised in zip(
        story["scenes"],
        candidate["scenes"]
    ):

        if original["scene_id"] != 5:

            assert original == revised

    assert candidate["scenes"][4]["image_prompt"] == (
        story["scenes"][4]["image_prompt"]
    )