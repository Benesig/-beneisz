import json
from pathlib import Path

from utils.quality_checker import evaluate_story_quality

file_path = Path(
    "outputs/20261210_222958/final_story.json"
)

with open(file_path, "r", encoding="utf-8") as file:
    story = json.load(file)

result = evaluate_story_quality(story)

print("=" * 40)
print("STORY QUALITY REPORT")
print("=" * 40)

print(f"Title: {story['title']}")
print(f"Total Scenes: {result['total_scenes']}")
print(f"Max Repetition: {result['max_repetition']}")
print(f"Repetition Ratio: {result['repetition_ratio']:.2%}")
print(f"Score: {result['score']}/100")
print(f"Threshold: {result['threshold']}")
print(f"Status: {result['status']}")

print("\nRepeated Phrases:")

for phrase, count in sorted(
    result["repeated_phrases"].items(),
    key=lambda item: item[1],
    reverse=True
)[:10]:
    print(f"{phrase}: {count} scenes")