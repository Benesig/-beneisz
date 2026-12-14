import json
import httpx
import ollama

from agents.editor_agent import edit_story

from config.settings import (
    MAX_RETRIES,
    QUALITY_THRESHOLD
)

from utils.validator import validate_story

from utils.quality_checker import (
    evaluate_story_quality,
    generate_quality_feedback
)


def improve_until_pass(story):

    # Validate the initial story
    validate_story(story)

    best_story = story

    best_result = evaluate_story_quality(
        story,
        threshold=QUALITY_THRESHOLD
    )

    best_score = best_result["score"]
    best_attempt = 0

    history = [{
        "attempt": 0,
        "score": best_score,
        "passed": best_result["passed"]
    }]

    print("\nAttempt: 0")
    print(f"Score: {best_score}/100")

    for attempt in range(1, MAX_RETRIES + 1):

        if best_result["passed"]:
            break

        print(f"\nAttempt: {attempt}")
        print("Improving best candidate...")

        try:
            feedback = generate_quality_feedback(
                best_result
            )

            candidate = edit_story(
                best_story,
                feedback
            )

            validate_story(candidate)

            result = evaluate_story_quality(
                candidate,
                threshold=QUALITY_THRESHOLD
            )

            score = result["score"]

            history.append({
                "attempt": attempt,
                "score": score,
                "passed": result["passed"]
            })

            print(f"Score: {score}/100")

            if score > best_score:

                best_story = candidate
                best_result = result
                best_score = score
                best_attempt = attempt

                print("New best candidate!")

            else:
                print("Keeping previous best candidate.")

        except (
            ValueError,
            KeyError,
            ConnectionError,
            httpx.RequestError,
            ollama.ResponseError
        ) as error:

            history.append({
                "attempt": attempt,
                "score": None,
                "passed": False,
                "error": str(error)
            })

            print(f"Attempt failed: {error}")
            print("Recovering previous best story.")

        print(f"Best Score: {best_score}/100")

    return {
        "story": best_story,
        "quality": best_result,
        "history": history,
        "best_attempt": best_attempt,
        "success": best_result["passed"]
    }