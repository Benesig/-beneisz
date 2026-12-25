import pytest

from utils.duration_controller import normalize_durations


def make_storyboard(durations):

    return {
        "title": "Test Story",
        "total_duration_seconds": sum(durations),
        "scenes": [
            {
                "scene_id": i,
                "duration_seconds": duration
            }
            for i, duration in enumerate(
                durations, start=1
            )
        ]
    }


def test_normalize_duration():

    storyboard = make_storyboard(
        [7, 5, 8, 7, 6, 5, 8, 8]
    )

    result = normalize_durations(storyboard)

    assert result["total_duration_seconds"] == 60

    assert sum(
        s["duration_seconds"]
        for s in result["scenes"]
    ) == 60


def test_original_unchanged():

    storyboard = make_storyboard([5, 10])

    normalize_durations(storyboard)

    assert storyboard["scenes"][0]["duration_seconds"] == 5
    assert storyboard["total_duration_seconds"] == 15


def test_already_correct_duration():

    storyboard = make_storyboard([30, 30])

    result = normalize_durations(storyboard)

    assert result == storyboard


def test_empty_scenes():

    storyboard = make_storyboard([])

    with pytest.raises(ValueError):
        normalize_durations(storyboard)


def test_negative_duration():

    storyboard = make_storyboard([10, -5])

    with pytest.raises(ValueError):
        normalize_durations(storyboard)


def test_target_too_short():

    storyboard = make_storyboard([5, 5, 5])

    with pytest.raises(ValueError):
        normalize_durations(
            storyboard,
            target_duration=2
        )