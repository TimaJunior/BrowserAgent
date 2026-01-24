from openai import OpenAI
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
ZENMUX_API_KEY = os.getenv("ZENMUX_API_KEY")

# Initialize the OpenAI client with ZenMux settings
client = OpenAI(
  base_url="https://zenmux.ai/api/v1",
  api_key=ZENMUX_API_KEY,
)

# Chat Completion
completion = client.chat.completions.create(
  model="z-ai/glm-4.6v-flash-free",
  messages=[
    {
      "role": "user",
      "content": "What is the meaning of life?"
    }
  ]
)

print("GLM 4.6v Response:")
print(completion.choices[0].message.content)