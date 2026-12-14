import json
from pathlib import Path

from utils.quality_checker import (
    evaluate_story_quality,
    generate_quality_feedback
)

file_path = Path(
    "outputs/20261210_222958/final_story.json"
)

with open(file_path, "r", encoding="utf-8") as file:
    story = json.load(file)

result = evaluate_story_quality(story)

feedback = generate_quality_feedback(result)

print("=" * 40)
print("QUALITY FEEDBACK")
print("=" * 40)

print(feedback)