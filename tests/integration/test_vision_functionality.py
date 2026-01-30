import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Test the vision functionality
try:
    from llm import ask_llm, ask_llm_with_vision
    print("Successfully imported both LLM functions")
    
    # Test text-only function
    response = ask_llm("What is the capital of France?")
    print("Text-only response:")
    print(response)
    print()
    
    # Test vision function (if we have an image)
    # For this test, we'll just verify the function exists
    print("Vision function is available:", callable(ask_llm_with_vision))
    
except ImportError as e:
    print(f"Import error: {e}")
except Exception as e:
    print(f"Error: {e}")