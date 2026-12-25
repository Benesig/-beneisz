from config.settings import (
    SCENE_COUNT,
    VIDEO_DURATION
)


def collect_entity_ids(entities, id_key):

    ids = set()

    for entity in entities:

        entity_id = entity[id_key]

        if not isinstance(entity_id, str) or not entity_id.strip():
            raise ValueError(f"Invalid {id_key}")

        if entity_id in ids:
            raise ValueError(
                f"Duplicate entity ID: {entity_id}"
            )

        ids.add(entity_id)

    return ids


def validate_storyboard(storyboard, visual_bible):

    errors = []

    if not isinstance(storyboard, dict):
        raise ValueError(
            "Storyboard must be a dictionary."
        )

    title = storyboard.get("title")

    if not isinstance(title, str) or not title.strip():
        errors.append("Invalid storyboard title.")

    scenes = storyboard.get("scenes")

    if not isinstance(scenes, list):
        raise ValueError("Scenes must be a list.")

    if len(scenes) != SCENE_COUNT:

        errors.append(
            f"Expected {SCENE_COUNT} scenes, "
            f"got {len(scenes)}."
        )

    character_ids = collect_entity_ids(
        visual_bible["characters"],
        "character_id"
    )

    prop_ids = collect_entity_ids(
        visual_bible["props"],
        "prop_id"
    )

    location_ids = collect_entity_ids(
        visual_bible["locations"],
        "location_id"
    )

    total_duration = 0

    required_text_fields = [
        "action",
        "camera_angle",
        "camera_movement",
        "lighting",
        "mood"
    ]

    for index, scene in enumerate(scenes, start=1):

        prefix = f"Scene {index}"

        if not isinstance(scene, dict):

            errors.append(
                f"{prefix}: Must be a dictionary."
            )

            continue

        scene_id = scene.get("scene_id")

        if type(scene_id) is not int or scene_id != index:

            errors.append(
                f"{prefix}: Invalid scene ID."
            )

        characters = scene.get("characters")

        if not isinstance(characters, list):

            errors.append(
                f"{prefix}: Characters must be a list."
            )

        else:

            for character_id in characters:

                if (
                    not isinstance(character_id, str)
                    or character_id not in character_ids
                ):

                    errors.append(
                        f"{prefix}: Unknown character "
                        f"{character_id}."
                    )

        props = scene.get("props")

        if not isinstance(props, list):

            errors.append(
                f"{prefix}: Props must be a list."
            )

        else:

            for prop_id in props:

                if (
                    not isinstance(prop_id, str)
                    or prop_id not in prop_ids
                ):

                    errors.append(
                        f"{prefix}: Unknown prop {prop_id}."
                    )

        location_id = scene.get("location_id")

        if "location_id" not in scene:

            errors.append(
                f"{prefix}: Missing location_id."
            )

        elif location_id is not None:

            if (
                not isinstance(location_id, str)
                or location_id not in location_ids
            ):

                errors.append(
                    f"{prefix}: Unknown location "
                    f"{location_id}."
                )

        for field in required_text_fields:

            value = scene.get(field)

            if (
                not isinstance(value, str)
                or not value.strip()
            ):

                errors.append(
                    f"{prefix}: Invalid {field}."
                )

        duration = scene.get("duration_seconds")

        if type(duration) is not int or duration <= 0:

            errors.append(
                f"{prefix}: Invalid duration."
            )

        else:

            total_duration += duration

    if total_duration != VIDEO_DURATION:

        errors.append(
            f"Expected duration: {VIDEO_DURATION}s, "
            f"got {total_duration}s."
        )

    declared_duration = storyboard.get(
        "total_duration_seconds"
    )

    if (
        type(declared_duration) is not int
        or declared_duration != total_duration
    ):

        errors.append(
            "Declared duration does not match "
            "actual duration."
        )

    if errors:

        raise ValueError("\n".join(errors))

    return True