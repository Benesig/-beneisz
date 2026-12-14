import pytest

from utils.quality_checker import (
    generate_ngrams,
    detect_repetition,
    detect_phrase_repetition,
    calculate_repetition_score,
    evaluate_story_quality
)


def test_generate_ngrams():
    result = generate_ngrams("HELLO", 2)

    assert result == ["HE", "EL", "LL", "LO"]


def test_short_text():
    result = generate_ngrams("HI", 5)

    assert result == []


def test_detect_repetition():
    story = {
        "scenes": [
            {"narration": "Ghost"},
            {"narration": "Door"},
            {"narration": "Ghost"}
        ]
    }

    result = detect_repetition(story)

    assert result == {"Ghost": 2}


def test_phrase_repetition():
    story = {
        "scenes": [
            {"narration": "ABC123"},
            {"narration": "XYZ123"}
        ]
    }

    result = detect_phrase_repetition(story, n=3)

    assert result["123"] == 2


def test_perfect_score():
    story = {
        "scenes": [
            {"narration": "A dark room"},
            {"narration": "Someone opened the door"}
        ]
    }

    result = calculate_repetition_score(story)

    assert result["score"] == 100


def test_zero_score():
    story = {
        "scenes": [
            {"narration": "This sentence is repeated"},
            {"narration": "This sentence is repeated"}
        ]
    }

    result = calculate_repetition_score(story)

    assert result["score"] == 0


def test_quality_gate_pass():
    story = {
        "scenes": [
            {"narration": "A dark room"},
            {"narration": "Someone opened the door"}
        ]
    }

    result = evaluate_story_quality(story)

    assert result["passed"] is True


def test_empty_story():
    story = {"scenes": []}

    with pytest.raises(ValueError):
        calculate_repetition_score(story)