import json
import pytest

from unittest.mock import patch

from pipelines.visual_pipeline import run_visual_pipeline

from config.settings import SCENE_COUNT, VIDEO_DURATION


@pytest.fixture
def story():

    return {
        "title": "Integration Test Story",
        "scenes": [
            {
                "scene_id": i + 1,
                "narration": f"Test narration {i + 1}",
                "image_prompt": "A dark room"
            }
            for i in range(SCENE_COUNT)
        ]
    }


@pytest.fixture
def bible():

    return {
        "characters": [],
        "props": [],
        "locations": []
    }


@pytest.fixture
def storyboard():

    return {
        "title": "Integration Test Story",
        "total_duration_seconds": SCENE_COUNT * 5,
        "scenes": [
            {
                "scene_id": i + 1,
                "characters": [],
                "props": [],
                "location_id": None,
                "action": "An empty dark room",
                "camera_angle": "Wide shot",
                "camera_movement": "Static",
                "lighting": "Moonlight",
                "mood": "Eerie",
                "duration_seconds": 5
            }
            for i in range(SCENE_COUNT)
        ]
    }


def test_visual_pipeline(
    story,
    bible,
    storyboard,
    tmp_path
):

    with patch(
        "pipelines.visual_pipeline.generate_characters",
        return_value=bible
    ), patch(
        "pipelines.visual_pipeline.generate_storyboard",
        return_value=storyboard
    ):

        result = run_visual_pipeline(
            story,
            tmp_path
        )

    assert result["scenes"] == SCENE_COUNT

    assert result["duration_seconds"] == VIDEO_DURATION

    assert result["structural_validation"] == "PASS"

    assert result["visual_approved"] is False

    assert (tmp_path / "visual_bible.json").exists()

    assert (tmp_path / "storyboard_raw.json").exists()

    assert (tmp_path / "storyboard_normalized.json").exists()

    assert (tmp_path / "visual_summary.json").exists()

    output = json.loads(
        (tmp_path / "image_prompts.json").read_text(
            encoding="utf-8"
        )
    )

    assert len(output["scenes"]) == SCENE_COUNT

    assert output["total_duration_seconds"] == VIDEO_DURATION


def test_pipeline_rejects_invalid_character(
    story,
    bible,
    storyboard,
    tmp_path
):

    storyboard["scenes"][0]["characters"] = [
        "CHAR_999"
    ]

    with patch(
        "pipelines.visual_pipeline.generate_characters",
        return_value=bible
    ), patch(
        "pipelines.visual_pipeline.generate_storyboard",
        return_value=storyboard
    ):

        with pytest.raises(
            ValueError,
            match="Unknown character"
        ):

            run_visual_pipeline(
                story,
                tmp_path
            )

    assert not (
        tmp_path / "image_prompts.json"
    ).exists()