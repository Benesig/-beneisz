from unittest.mock import patch

from config.settings import (
    SCENE_COUNT,
    MAX_RETRIES
)

from utils.retry_controller import improve_until_pass


def create_story(repeated=False):

    scenes = []

    for i in range(1, SCENE_COUNT + 1):

        if repeated:
            narration = "This sentence is repeated."
        else:
            narration = f"Scene {i}"

        scenes.append({
            "scene_id": i,
            "narration": narration,
            "image_prompt": "A cinematic horror scene"
        })

    return {
        "title": "Test Story",
        "genre": "Horror",
        "scenes": scenes
    }


def test_retry_success():

    bad_story = create_story(repeated=True)
    good_story = create_story(repeated=False)

    with patch(
        "utils.retry_controller.edit_story",
        return_value=good_story
    ) as mock_editor:

        result = improve_until_pass(bad_story)

        assert result["success"] is True
        assert result["best_attempt"] == 1
        assert result["quality"]["score"] == 100

        assert mock_editor.call_count == 1


def test_retry_limit():

    bad_story = create_story(repeated=True)

    with patch(
        "utils.retry_controller.edit_story",
        return_value=bad_story
    ) as mock_editor:

        result = improve_until_pass(bad_story)

        assert result["success"] is False
        assert result["best_attempt"] == 0

        assert mock_editor.call_count == MAX_RETRIES


def test_error_recovery():

    bad_story = create_story(repeated=True)

    with patch(
        "utils.retry_controller.edit_story",
        side_effect=ValueError("Invalid JSON")
    ) as mock_editor:

        result = improve_until_pass(bad_story)

        assert result["success"] is False
        assert result["story"] == bad_story
        assert result["best_attempt"] == 0

        assert mock_editor.call_count == MAX_RETRIES

        assert "error" in result["history"][1]


def test_no_retry_needed():

    good_story = create_story(repeated=False)

    with patch(
        "utils.retry_controller.edit_story"
    ) as mock_editor:

        result = improve_until_pass(good_story)

        assert result["success"] is True
        assert result["best_attempt"] == 0

        mock_editor.assert_not_called()