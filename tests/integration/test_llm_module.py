import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from llm import ask_llm

# Test the ask_llm function with GLM 4.6v
response = ask_llm("What is the capital of France?")
print("GLM 4.6v Response via llm.py:")
print(response)