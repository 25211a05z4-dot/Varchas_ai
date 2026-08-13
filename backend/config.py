import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SECRET_KEY = os.getenv("SECRET_KEY", "varchas_super_secret_hackathon_jwt_key_2026_roots_to_growth")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 days

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
LLM_API_KEY = os.getenv("LLM_API_KEY", "")
VISION_API_KEY = os.getenv("VISION_API_KEY", os.getenv("GEMINI_API_KEY", os.getenv("LLM_API_KEY", "")))

CONFIDENCE_THRESHOLD_HIGH = float(os.getenv("CONFIDENCE_THRESHOLD_HIGH", "0.80"))
CONFIDENCE_THRESHOLD_LOW = float(os.getenv("CONFIDENCE_THRESHOLD_LOW", "0.60"))

DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR}/varchas.db")
