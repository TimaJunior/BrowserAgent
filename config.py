import os
from dotenv import load_dotenv

load_dotenv()

# --- ZenMux API Settings (OpenAI compatible) ---
ZENMUX_API_URL = "https://zenmux.ai/api/v1"
ZENMUX_API_KEY = os.getenv("ZENMUX_API_KEY")
ZENMUX_MODEL = "z-ai/glm-4.7-flash-free"
