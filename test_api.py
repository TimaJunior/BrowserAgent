import os
from dotenv import load_dotenv

# --- SETTINGS ---
# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("ZENMUX_API_KEY")

# API details
URL = "https://zenmux.ai/api/v1/chat/completions"
MODEL = "z-ai/glm-4.6v-flash-free" # Updated model to GLM 4.6v
# --- END SETTINGS ---