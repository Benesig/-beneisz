from copy import deepcopy

from config.settings import VIDEO_DURATION


def normalize_durations(
    storyboard,
    target_duration=VIDEO_DURATION
):

    result = deepcopy(storyboard)

    scenes = result["scenes"]

    if not scenes:
        raise ValueError("Storyboard has no scenes.")

    if type(target_duration) is not int:
        raise ValueError("Target duration must be an integer.")

    if target_duration < len(scenes):
        raise ValueError("Target duration is too short.")

    durations = [
        scene["duration_seconds"]
        for scene in scenes
    ]

    if any(
        type(d) is not int or d <= 0
        for d in durations
    ):
        raise ValueError(
            "Durations must be positive integers."
        )

    actual_duration = sum(durations)

    if actual_duration == target_duration:
        result["total_duration_seconds"] = target_duration
        return result

    available_duration = target_duration - len(scenes)

    scaled = [
        1 + (d / actual_duration) * available_duration
        for d in durations
    ]

    normalized = [
        int(d) for d in scaled
    ]

    remaining = target_duration - sum(normalized)

    ranked_indices = sorted(
        range(len(scenes)),
        key=lambda i: scaled[i] - normalized[i],
        reverse=True
    )

    for i in ranked_indices[:remaining]:
        normalized[i] += 1

    for scene, duration in zip(scenes, normalized):
        scene["duration_seconds"] = duration

    result["total_duration_seconds"] = sum(normalized)

    return result