#!/usr/bin/env python3
"""
Jarvis Agent - LiveKit Production Deployment
This is the production entry point for deploying to LiveKit Cloud
"""

import os
import sys
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import the agent
from agent import entrypoint, Assistant

# LiveKit Agent Framework
from livekit import agents
from livekit.agents import AgentServer

# Check for required credentials
def check_credentials():
    """Verify all required credentials are set"""
    required_vars = [
        "LIVEKIT_API_KEY",
        "LIVEKIT_API_SECRET",
        "LIVEKIT_URL",
    ]
    
    missing = []
    for var in required_vars:
        if not os.getenv(var):
            missing.append(var)
    
    if missing:
        print(f"❌ Missing environment variables: {', '.join(missing)}")
        print("\nPlease set these in your env.txt or system environment:")
        for var in missing:
            print(f"  {var}=<your_value>")
        return False
    
    print("✅ All credentials verified!")
    print(f"   LiveKit URL: {os.getenv('LIVEKIT_URL')}")
    return True

def build_server() -> AgentServer:
    """Create an AgentServer that uses your existing entrypoint."""
    print("🤖 Setting up Jarvis Agent for LiveKit (server mode)...")
    server = AgentServer()

    @server.rtc_session()
    async def jarvis_session(ctx: agents.JobContext):
        # Re-use your existing async entrypoint from agent.py
        await entrypoint(ctx)

    return server

def main():
    """Main entry point for LiveKit deployment"""
    print("=" * 70)
    print("JARVIS AGENT - LIVEKIT DEPLOYMENT")
    print("=" * 70)
    
    # Check credentials
    if not check_credentials():
        sys.exit(1)
    
    print("\n📡 Connecting to LiveKit...")
    print(f"   URL: {os.getenv('LIVEKIT_URL')}")
    
    print("\n🚀 Starting Jarvis Voice Agent...")
    print("\nAgent is now online and ready to accept voice connections!")
    print("=" * 70)

    # Run the agent using the new Agents server/CLI API
    try:
        server = build_server()
        agents.cli.run_app(server)
    except Exception as e:
        logger.error(f"Failed to run agent: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
