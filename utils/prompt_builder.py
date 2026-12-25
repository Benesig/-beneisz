from config.settings import (
    VISUAL_STYLE,
    ASPECT_RATIO,
    IMAGE_QUALITY_PROMPT,
    NEGATIVE_PROMPT
)


def join_descriptions(*values):

    return ", ".join(
        value.strip()
        for value in values
        if isinstance(value, str) and value.strip()
    )


def create_entity_lookup(entities, id_key):

    lookup = {}

    for entity in entities:

        entity_id = entity[id_key]

        if entity_id in lookup:
            raise ValueError(
                f"Duplicate entity ID: {entity_id}"
            )

        lookup[entity_id] = entity

    return lookup


def build_character_description(character):

    appearance = character["appearance"]
    outfit = character["outfit"]

    age = character.get("age")

    age_description = (
        f"{age}-year-old"
        if age is not None
        else ""
    )

    return join_descriptions(
        age_description,
        character.get("gender"),
        appearance.get("ethnicity"),
        appearance.get("hair"),
        appearance.get("face"),
        appearance.get("body_type"),
        outfit.get("top"),
        outfit.get("bottom"),
        outfit.get("footwear")
    )


def build_prop_description(prop):

    return join_descriptions(
        prop.get("description"),
        prop.get("material"),
        prop.get("color"),
        prop.get("condition")
    )


def build_location_description(location):

    return join_descriptions(
        location.get("description"),
        location.get("architecture"),
        location.get("atmosphere")
    )


def build_image_prompts(storyboard, visual_bible):

    character_lookup = create_entity_lookup(
        visual_bible["characters"],
        "character_id"
    )

    prop_lookup = create_entity_lookup(
        visual_bible["props"],
        "prop_id"
    )

    location_lookup = create_entity_lookup(
        visual_bible["locations"],
        "location_id"
    )

    visual_style = visual_bible.get(
        "visual_style", {}
    )

    results = []

    for scene in storyboard["scenes"]:

        character_descriptions = []

        for character_id in scene["characters"]:

            character = character_lookup[character_id]

            description = build_character_description(
                character
            )

            character_descriptions.append(description)

        prop_descriptions = []

        for prop_id in scene["props"]:

            prop = prop_lookup[prop_id]

            description = build_prop_description(prop)

            prop_descriptions.append(description)

        location_description = ""

        location_id = scene["location_id"]

        if location_id is not None:

            location = location_lookup[location_id]

            location_description = (
                build_location_description(location)
            )

        positive_prompt = join_descriptions(
            visual_style.get("art_style", VISUAL_STYLE),
            visual_style.get("color_palette"),
            "; ".join(character_descriptions),
            "; ".join(prop_descriptions),
            location_description,
            scene["action"],
            scene["camera_angle"],
            scene["lighting"],
            scene["mood"],
            "vertical composition",
            IMAGE_QUALITY_PROMPT
        )

        results.append({
            "scene_id": scene["scene_id"],
            "positive_prompt": positive_prompt,
            "negative_prompt": NEGATIVE_PROMPT,
            "aspect_ratio": ASPECT_RATIO,
            "duration_seconds": scene["duration_seconds"],
            "camera_movement": scene["camera_movement"]
        })

    return {
        "title": storyboard["title"],
        "total_duration_seconds": sum(
            scene["duration_seconds"]
            for scene in results
        ),
        "scenes": results
    }