# GLM 4.6v Integration with Zenmux.ai

This document explains how to integrate the GLM 4.6v model from Zenmux.ai into your project.

## Setup

1. **API Key**: Store your Zenmux API key in a `.env` file:
   ```
   ZENMUX_API_KEY=sk-ai-v1-bf8aa5fa6f6ea483770428996dfd855242f2091111a895d82845bfde11fcc49c
   ```

2. **Dependencies**: Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configuration**: The `config.py` file contains the API settings:
   ```python
   ZENMUX_API_URL = "https://zenmux.ai/api/v1"
   ZENMUX_API_KEY = os.getenv("ZENMUX_API_KEY")
   ZENMUX_MODEL = "z-ai/glm-4.6v-flash-free"
   ```

## Usage

### Method 1: Using OpenAI SDK (Recommended)

```python
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
ZENMUX_API_KEY = os.getenv("ZENMUX_API_KEY")

client = OpenAI(
  base_url="https://zenmux.ai/api/v1",
  api_key=ZENMUX_API_KEY,
)

completion = client.chat.completions.create(
  model="z-ai/glm-4.6v-flash-free",
  messages=[
    {
      "role": "user",
      "content": "What is the meaning of life?"
    }
  ]
)
print(completion.choices[0].message.content)
```

### Method 2: Using the llm.py module

The project includes an `llm.py` module with two functions:

1. `ask_llm(prompt: str) -> str`: For text-only prompts
2. `ask_llm_with_vision(prompt: str, image_path: str) -> str`: For multimodal prompts with images

Example usage:
```python
from llm import ask_llm

response = ask_llm("What is the capital of France?")
print(response)
```

## Testing

Run the provided test scripts to verify the integration:

```bash
python test_glm_integration.py
python test_llm_module.py
```

## Troubleshooting

1. Ensure your API key is correct and active
2. Check that you have internet connectivity
3. Verify that the required packages are installed
4. Check the model name is correct: `z-ai/glm-4.6v-flash-free`