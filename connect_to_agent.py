#!/usr/bin/env python3
"""
Simple client to connect to Jarvis Agent via LiveKit
"""

import asyncio
import os
from dotenv import load_dotenv
from livekit import api, rtc

# Load environment variables
load_dotenv("env.txt")

LIVEKIT_URL = os.getenv("LIVEKIT_URL")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")

async def connect_to_agent():
    """Connect to Jarvis Agent in LiveKit room"""
    
    print("🔗 Connecting to Jarvis Agent...")
    print(f"📍 LiveKit URL: {LIVEKIT_URL}")
    
    # Create room access token
    at = api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
    at.identity = "client-user"
    at.name = "Client User"
    at.grants = api.VideoGrants(
        room_join=True, 
        room="jarvis-room", 
        can_publish=True,
        can_publish_data=True,
        can_subscribe=True
    )
    token = at.to_jwt()
    
    print(f"✅ Token generated successfully")
    
    # Create room
    room = rtc.Room()
    
    try:
        await room.connect(LIVEKIT_URL, token)
        print("🎉 Connected to Jarvis Agent!")
        print("🎤 Agent is ready to interact")
        print(f"📍 Room ID: jarvis-room")
        print("Press Ctrl+C to disconnect\n")
        
        # Keep connection alive
        try:
            while True:
                await asyncio.sleep(1)
        except KeyboardInterrupt:
            print("\n👋 Disconnecting...")
            await room.aclose()
            print("✅ Disconnected")
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure agent.py is running in another terminal")
        print("2. Check LiveKit credentials in env.txt")
        print("3. Verify LiveKit server is accessible")
        raise

if __name__ == "__main__":
    print("=" * 60)
    print("JARVIS AGENT - CLIENT CONNECTION")
    print("=" * 60)
    print()
    
    try:
        asyncio.run(connect_to_agent())
    except KeyboardInterrupt:
        print("\n✋ Connection interrupted by user")
    except Exception as e:
        print(f"❌ Error: {e}")
