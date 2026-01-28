#!/usr/bin/env powershell
# Quick Reference - Jarvis Agent Deployment

Write-Host @"
╔════════════════════════════════════════════════════════════════╗
║         JARVIS AGENT - ONLINE DEPLOYMENT QUICK START          ║
╚════════════════════════════════════════════════════════════════╝

📦 DEPLOYMENT STATUS: READY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ WHAT'S BEEN CREATED:
  ✓ deploy_livekit.py         - Production entry point
  ✓ deploy_setup.ps1          - Setup verification script
  ✓ docker-compose.yml        - Docker configuration
  ✓ DEPLOYMENT_GUIDE.md       - Complete guide
  ✓ DEPLOYMENT_READY.md       - Quick reference
  ✓ requirements.txt          - Dependencies (installed)
  ✓ All dependencies          - Already installed

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔑 STEP 1: GET LIVEKIT CREDENTIALS (FREE)
  1. Visit: https://livekit.io/cloud
  2. Sign up (free tier available)
  3. Create a new project
  4. Copy your credentials:
     - LIVEKIT_API_KEY
     - LIVEKIT_API_SECRET
     - LIVEKIT_URL (wss://...)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 STEP 2: UPDATE env.txt
  Open env.txt and replace:
    LIVEKIT_API_KEY=<your_key>
    LIVEKIT_API_SECRET=<your_secret>
    LIVEKIT_URL=<your_url>

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ STEP 3: VERIFY SETUP
  Run: powershell -File deploy_setup.ps1
  
  Expected output: [+] DEPLOYMENT READY!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🚀 STEP 4: DEPLOY AGENT

  Option A - Local (Development):
    python deploy_livekit.py

  Option B - LiveKit CLI (Recommended):
    livekit-agents dev agent.py

  Option C - Docker:
    docker-compose up --build

  Option D - Cloud (Render.com, Railway, etc):
    See DEPLOYMENT_GUIDE.md for instructions

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 DEPLOYMENT CHECKLIST

  [ ] LiveKit account created
  [ ] API keys obtained from https://livekit.io/cloud
  [ ] env.txt updated with credentials
  [ ] deploy_setup.ps1 returns "[+] DEPLOYMENT READY!"
  [ ] Agent started with: python deploy_livekit.py
  [ ] Agent is receiving voice connections
  [ ] Monitoring logs for errors
  [ ] Deployed to production platform

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📚 DOCUMENTATION

  Main Guide:         DEPLOYMENT_GUIDE.md
  Quick Reference:    DEPLOYMENT_READY.md
  LiveKit Docs:       https://docs.livekit.io
  Agent Framework:    https://docs.livekit.io/agents
  GitHub:             https://github.com/livekit/agents

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 NEXT ACTIONS

  1. Go to https://livekit.io/cloud
  2. Create account (takes 2 minutes)
  3. Copy API credentials
  4. Update env.txt
  5. Run deploy_setup.ps1
  6. Deploy with: python deploy_livekit.py

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎉 Your Jarvis Agent is ready to go online!

Questions? See DEPLOYMENT_GUIDE.md for detailed help.

"@ -ForegroundColor Cyan
