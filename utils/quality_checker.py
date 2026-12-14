from collections import Counter


def detect_repetition(story):
    narrations = []

    for scene in story["scenes"]:
        narration = scene["narration"]
        narrations.append(narration.strip())

    counts = Counter(narrations)

    repeated = {}

    for text, count in counts.items():
        if count > 1:
            repeated[text] = count

    return repeated


def generate_ngrams(text, n=15):
    text = text.strip()

    ngrams = []

    for i in range(len(text) - n + 1):
        gram = text[i:i + n]
        ngrams.append(gram)

    return ngrams


def detect_phrase_repetition(story, n=15):
    all_ngrams = []

    for scene in story["scenes"]:
        narration = scene["narration"]

        scene_ngrams = generate_ngrams(
            narration,
            n
        )

        all_ngrams.extend(set(scene_ngrams))

    counts = Counter(all_ngrams)

    repeated = {}

    for text, count in counts.items():
        if count > 1:
            repeated[text] = count

    return repeated

def calculate_repetition_score(story, n=15):
    total_scenes = len(story["scenes"])

    if total_scenes == 0:
        raise ValueError("Story has no scenes.")

    repeated = detect_phrase_repetition(story, n)

    max_repetition = max(
        repeated.values(),
        default=1
    )

    if total_scenes == 1:
        repetition_ratio = 0.0
    else:
        repetition_ratio = (
            (max_repetition - 1)
            / (total_scenes - 1)
        )

    score = 100 * (1 - repetition_ratio)

    return {
        "total_scenes": total_scenes,
        "max_repetition": max_repetition,
        "repetition_ratio": round(repetition_ratio, 4),
        "score": round(score, 2),
        "repeated_phrases": repeated
    }

def evaluate_story_quality(story, threshold=80):
    result = calculate_repetition_score(story)

    score = result["score"]

    result["threshold"] = threshold
    result["passed"] = score >= threshold

    if result["passed"]:
        result["status"] = "PASS"
    else:
        result["status"] = "FAIL"

    return result    

def generate_quality_feedback(result):
    if result["passed"]:
        return "The story passed the repetition check."

    feedback = [
        "The story failed the repetition check.",
        f"Current score: {result['score']}/100",
        f"Required score: {result['threshold']}/100",
        "",
        "Repeated phrases:"
    ]

    repeated = sorted(
        result["repeated_phrases"].items(),
        key=lambda item: (-item[1], item[0])
    )

    for phrase, count in repeated[:10]:
        feedback.append(
            f"- '{phrase}' appears in {count} scenes."
        )

    feedback.extend([
        "",
        "Rewrite repetitive narration.",
        "Use natural and varied Thai expressions.",
        "Avoid repeating the same emotional reactions.",
        "Maintain the original story and plot twist.",
        "Keep exactly 8 scenes."
    ])

    return "\n".join(feedback)