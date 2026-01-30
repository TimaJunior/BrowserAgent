import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from browser import BrowserController

# Test the scroll functionality
try:
    browser = BrowserController()
    
    # Navigate to a webpage
    print("Navigating to https://www.example.com")
    result = browser.goto("https://www.example.com")
    print(result)
    
    # Test scroll down
    print("\nTesting scroll down:")
    result = browser.scroll("down")
    print(result)
    
    # Test scroll up
    print("\nTesting scroll up:")
    result = browser.scroll("up")
    print(result)
    
    # Close the browser
    browser.close()
    print("\nBrowser closed successfully")
    
except Exception as e:
    print(f"Error: {e}")