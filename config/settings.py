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

VISUAL_STYLE = "Cinematic realistic horror"

ASPECT_RATIO = "9:16"

CHARACTER_TEMPERATURE = 0.3

# Storyboard settings
STORYBOARD_TEMPERATURE = 0.3

# Image prompt settings

IMAGE_QUALITY_PROMPT = (
    "highly detailed, cinematic composition, "
    "realistic textures, sharp focus"
)

NEGATIVE_PROMPT = (
    "low quality, blurry, distorted face, "
    "bad anatomy, extra fingers, extra limbs, "
    "duplicate characters, watermark, logo, "
    "unwanted text, cartoon, anime, overexposed"
)