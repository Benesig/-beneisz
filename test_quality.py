from utils.quality_checker import (
    generate_ngrams,
    detect_phrase_repetition
)

story = {
    "title": "Test Story",
    "scenes": [
        {
            "narration":
            "เธอเปิดประตู ทำให้เธอสั่นอย่างหนัก"
        },
        {
            "narration":
            "เธอได้ยินเสียงผี ทำให้เธอสั่นอย่างหนัก"
        },
        {
            "narration":
            "เธอเห็นเงาปริศนา ทำให้เธอสั่นอย่างหนัก"
        }
    ]
}

print("N-gram Test:")
print(generate_ngrams("HELLO", 2))

print("\nRepeated Phrases:")

result = detect_phrase_repetition(story)

for phrase, count in sorted(result.items()):
    print(f"{phrase}: {count} scenes")