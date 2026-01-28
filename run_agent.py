#!/usr/bin/env python3
"""
Jarvis Agent - Simplified Deployment
For production deployment, use Docker or cloud providers
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 70)
print("JARVIS AGENT - LIVEKIT DEPLOYMENT")
print("=" * 70)
print("✅ Jarvis Agent Configuration Check")
print()

# Check credentials
required_vars = [
    "LIVEKIT_API_KEY",
    "LIVEKIT_API_SECRET",
    "LIVEKIT_URL"
]

all_set = True
for var in required_vars:
    value = os.getenv(var)
    if value:
        display_value = value[:10] + "***" if len(value) > 10 else value
        print(f"  ✅ {var}: {display_value}")
    else:
        print(f"  ❌ {var}: NOT SET")
        all_set = False

print()
if all_set:
    print("✅ All credentials configured!")
    print()
    print("🚀 DEPLOYMENT OPTIONS:")
    print()
    print("1. DOCKER (Recommended for Production):")
    print("   docker-compose up --build")
    print()
    print("2. CLOUD DEPLOYMENT (Render/Railway/Heroku):")
    print("   - Push code to GitHub")
    print("   - Connect to Render.com or Railway.app")
    print("   - Set environment variables")
    print("   - Deploy")
    print()
    print("3. LOCAL TESTING (Development Only):")
    print("   pip install livekit livekit-agents")
    print("   python -c 'from livekit import agents; agents.run()'")
    print()
else:
    print("❌ Missing credentials in env.txt!")
    print("Please update env.txt with your LiveKit credentials first.")
    print()
    print("See DEPLOYMENT_GUIDE.md for instructions.")


