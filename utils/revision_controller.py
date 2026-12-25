from copy import deepcopy

from utils.validator import validate_story


def validate_revisions(revisions, target_scenes):

    if not isinstance(revisions, dict):

        raise ValueError(
            "Revisions must be a dictionary."
        )

    items = revisions.get("revisions")

    if not isinstance(items, list):

        raise ValueError(
            "Revisions must contain a list."
        )

    expected_ids = set(target_scenes)

    received_ids = set()

    for item in items:

        if not isinstance(item, dict):

            raise ValueError(
                "Invalid revision item."
            )

        scene_id = item.get("scene_id")

        if type(scene_id) is not int:

            raise ValueError(
                "Invalid revision scene ID."
            )

        if scene_id not in expected_ids:

            raise ValueError(
                f"Unexpected scene ID: {scene_id}"
            )

        if scene_id in received_ids:

            raise ValueError(
                f"Duplicate scene ID: {scene_id}"
            )

        narration = item.get("narration")

        if (
            not isinstance(narration, str)
            or not narration.strip()
        ):

            raise ValueError(
                f"Invalid narration: Scene {scene_id}"
            )

        received_ids.add(scene_id)

    if received_ids != expected_ids:

        missing_ids = expected_ids - received_ids

        raise ValueError(
            f"Missing revisions: {sorted(missing_ids)}"
        )

    return True


def merge_revisions(story, revisions, target_scenes):

    validate_story(story)

    valid_ids = {
        scene["scene_id"]
        for scene in story["scenes"]
    }

    if any(
        type(scene_id) is not int
        or scene_id not in valid_ids
        for scene_id in target_scenes
    ):

        raise ValueError("Invalid target scene IDs.")

    validate_revisions(
        revisions,
        target_scenes
    )

    result = deepcopy(story)

    revision_lookup = {
        item["scene_id"]: item["narration"]
        for item in revisions["revisions"]
    }

    for scene in result["scenes"]:

        scene_id = scene["scene_id"]

        if scene_id in revision_lookup:

            scene["narration"] = revision_lookup[
                scene_id
            ]

    validate_story(result)

    return result