import json

from datetime import datetime

from config.settings import (
    OUTPUT_DIR,
    QUALITY_THRESHOLD
)

from utils.validator import validate_story

from utils.quality_checker import (
    evaluate_story_quality
)

from pipelines.visual_pipeline import (
    run_visual_pipeline
)


def create_test_story():

    return {
        "title": "กล้องวงจรปิดชั้น 13",
        "genre": "Horror",
        "scenes": [
            {
                "scene_id": 1,
                "narration": "ตอนตีสอง นนท์ รปภ.กะดึก เห็นผู้หญิงยืนอยู่หน้าลิฟต์ชั้นสิบสาม",
                "image_prompt": "Thai security guard watching a mysterious woman on a CCTV monitor"
            },
            {
                "scene_id": 2,
                "narration": "เขาหยิบวิทยุขึ้นมาถามเพื่อนร่วมงาน แต่ไม่มีใครตอบกลับ",
                "image_prompt": "Security guard holding a radio in a dark control room"
            },
            {
                "scene_id": 3,
                "narration": "นนท์เปิดแผนผังอาคาร แล้วพบว่าตึกนี้มีเพียงสิบสองชั้น",
                "image_prompt": "Security guard examining a twelve-floor building map"
            },
            {
                "scene_id": 4,
                "narration": "ภาพบนจอเปลี่ยนไป หญิงชุดขาวหันมามองกล้องช้า ๆ",
                "image_prompt": "Mysterious woman in white staring directly into a surveillance camera"
            },
            {
                "scene_id": 5,
                "narration": "ทันใดนั้น ประตูลิฟต์ด้านหลังเขาก็เปิดออกเอง",
                "image_prompt": "Elevator doors opening behind a frightened security guard"
            },
            {
                "scene_id": 6,
                "narration": "ภายในไม่มีใคร มีเพียงบัตรพนักงานเก่าวางอยู่บนพื้น",
                "image_prompt": "Old employee identification card lying inside an empty elevator"
            },
            {
                "scene_id": 7,
                "narration": "เขาหยิบมันขึ้นมา รูปบนบัตรเป็นใบหน้าของเขาเอง",
                "image_prompt": "Security guard holding an old identification card with his own photograph"
            },
            {
                "scene_id": 8,
                "narration": "ใต้รูปเขียนว่า เสียชีวิตเมื่อสิบปีก่อน ก่อนที่หน้าจอทุกตัวจะดับลง",
                "image_prompt": "Close-up of an old employee card as surveillance monitors go dark"
            }
        ]
    }


def main():

    print("=" * 50)
    print("REAL VISUAL PIPELINE TEST")
    print("=" * 50)

    story = create_test_story()

    validate_story(story)

    quality = evaluate_story_quality(
        story,
        threshold=QUALITY_THRESHOLD
    )

    print(f"Title: {story['title']}")
    print(f"Quality Score: {quality['score']}")
    print(f"Quality Passed: {quality['passed']}")

    if not quality["passed"]:

        print("Test story failed quality gate.")

        return 2

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    run_dir = OUTPUT_DIR / (
        f"visual_test_{timestamp}"
    )

    run_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    (run_dir / "test_story.json").write_text(
        json.dumps(
            story,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    (run_dir / "quality_report.json").write_text(
        json.dumps(
            quality,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    try:

        result = run_visual_pipeline(
            story,
            run_dir
        )

    except Exception as error:

        print(f"\nVisual Pipeline Error: {error}")

        (run_dir / "error.txt").write_text(
            str(error),
            encoding="utf-8"
        )

        print(f"Saved to: {run_dir}")

        return 1

    print("\n" + "=" * 50)
    print("REAL VISUAL TEST REPORT")
    print("=" * 50)

    print(json.dumps(
        result,
        ensure_ascii=False,
        indent=4
    ))

    print(f"\nSaved to: {run_dir}")

    return 0


if __name__ == "__main__":

    raise SystemExit(main())