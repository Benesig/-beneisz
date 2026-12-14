
from config.settings import SCENE_COUNT


def validate_story(story):

    if not isinstance(story, dict):
        raise ValueError("Story must be a dictionary.")

    title = story.get("title")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Invalid story title.")

    scenes = story.get("scenes")

    if not isinstance(scenes, list):
        raise ValueError("Scenes must be a list.")

    if len(scenes) != SCENE_COUNT:
        raise ValueError("Incorrect number of scenes.")

    for index, scene in enumerate(scenes, start=1):

        if not isinstance(scene, dict):
            raise ValueError("Invalid scene structure.")

        if scene.get("scene_id") != index:
            raise ValueError("Incorrect scene ID.")

        for key in ("narration", "image_prompt"):

            value = scene.get(key)

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"Invalid {key} in scene {index}."
                )

    return True
