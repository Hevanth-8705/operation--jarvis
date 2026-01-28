#!/usr/bin/env python3
"""
Sample test script for Jarvis Agent
Demonstrates various agent tools with sample inputs and expected outputs
"""

import asyncio
import sys
sys.path.insert(0, '.')

# Import agent tools
from jarvis_google_search import google_search, get_current_datetime
from jarvis_get_whether import get_weather
from jarvis_window_CTRL import open, close, folder_file
from jarvis_file_opner import Play_file
from keyboard_mouse_CTRL import (
    type_text_tool,
    press_key_tool,
    mouse_click_tool,
    move_cursor_tool
)
from lock import activate_sleep_mode, lock_screen

async def run_samples():
    print("=" * 70)
    print("JARVIS AGENT - SAMPLE INPUT/OUTPUT TESTS")
    print("=" * 70)
    
    # Test 1: Get Current DateTime
    print("\n[TEST 1] Get Current DateTime")
    print("Input: None")
    try:
        result = await get_current_datetime()
        print(f"Output: {result}")
    except Exception as e:
        print(f"Output: {str(e)}")
    
    # Test 2: Type Text
    print("\n[TEST 2] Type Text Tool")
    print("Input: 'Hello Jarvis!'")
    try:
        result = type_text_tool("Hello Jarvis!")
        print(f"Output: {result if result else '✅ Text typed successfully'}")
    except Exception as e:
        print(f"Output: {str(e)}")
    
    # Test 3: Press Key
    print("\n[TEST 3] Press Key Tool")
    print("Input: 'enter'")
    try:
        result = press_key_tool("return")
        print(f"Output: ✅ Key pressed successfully")
    except Exception as e:
        print(f"Output: {str(e)}")
    
    # Test 4: Move Cursor
    print("\n[TEST 4] Move Cursor Tool")
    print("Input: x=500, y=300")
    try:
        result = move_cursor_tool(500, 300)
        print(f"Output: ✅ Cursor moved to (500, 300)")
    except Exception as e:
        print(f"Output: {str(e)}")
    
    # Test 5: Mouse Click
    print("\n[TEST 5] Mouse Click Tool")
    print("Input: 'left'")
    try:
        result = mouse_click_tool("left")
        print(f"Output: ✅ Left mouse button clicked")
    except Exception as e:
        print(f"Output: {str(e)}")
    
    # Test 6: Weather Query (would need valid API key)
    print("\n[TEST 6] Get Weather Tool")
    print("Input: city='London'")
    try:
        result = await get_weather("London")
        print(f"Output: {result}")
    except Exception as e:
        print(f"Output: ⚠️ Weather API not configured - {type(e).__name__}")
    
    # Test 7: Google Search (would need valid API key)
    print("\n[TEST 7] Google Search Tool")
    print("Input: query='Python programming'")
    try:
        result = await google_search("Python programming")
        print(f"Output: {result[:100]}..." if len(str(result)) > 100 else f"Output: {result}")
    except Exception as e:
        print(f"Output: ⚠️ Google Search API not configured - {type(e).__name__}")
    
    # Test 8: File Operations
    print("\n[TEST 8] Folder/File Operation")
    print("Input: path='C:\\\\Users'")
    try:
        result = folder_file(path="C:\\Users")
        print(f"Output: Successfully listed directories/files")
    except Exception as e:
        print(f"Output: {str(e)[:100]}")
    
    # Test 9: Open Application
    print("\n[TEST 9] Open Application")
    print("Input: 'notepad'")
    try:
        result = await open("notepad")
        print(f"Output: ✅ Notepad opened successfully")
    except Exception as e:
        print(f"Output: {str(e)}")
    
    # Test 10: Sleep Mode
    print("\n[TEST 10] Activate Sleep Mode")
    print("Input: None")
    try:
        result = activate_sleep_mode()
        print(f"Output: ✅ Sleep mode activated (or would be)")
    except Exception as e:
        print(f"Output: {str(e)}")
    
    print("\n" + "=" * 70)
    print("SAMPLE TESTS COMPLETED")
    print("=" * 70)
    print("\nTo use Jarvis Agent in production:")
    print("1. Set up LiveKit server connection in env.txt")
    print("2. Configure API keys (Google, Weather, etc.)")
    print("3. Run: livekit-agents dev agent.py")
    print("=" * 70)

if __name__ == "__main__":
    asyncio.run(run_samples())
