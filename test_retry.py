import json
from pathlib import Path

from utils.retry_controller import improve_until_pass

file_path = Path(
    "outputs/20261210_222958/final_story.json"
)

with open(file_path, "r", encoding="utf-8") as file:
    story = json.load(file)

result = improve_until_pass(story)

print("\n" + "=" * 40)
print("FINAL RETRY REPORT")
print("=" * 40)

print(f"Success: {result['success']}")
print(f"Final Score: {result['quality']['score']}")

print("\nAttempt History:")

for item in result["history"]:
    print(item)

output_path = Path(
    "outputs/retry_test_result.json"
)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(
        result,
        file,
        ensure_ascii=False,
        indent=4
    )

print(f"\nSaved to: {output_path}")