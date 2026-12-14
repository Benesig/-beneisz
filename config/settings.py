from pathlib import Path

MODEL_NAME = "qwen2.5:7b"

STORY_LANGUAGE = "Thai"

STORY_GENRE = "Horror"

VIDEO_DURATION = 60

SCENE_COUNT = 8

TEMPERATURE = 0.4

BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = BASE_DIR / "outputs"

QUALITY_THRESHOLD = 80
MAX_RETRIES = 3

