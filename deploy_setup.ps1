#!/usr/bin/env powershell
<#
Jarvis Agent - Quick Deployment Script
This script automates the deployment setup for Windows
#>

Write-Host "=" * 70 -ForegroundColor Cyan
Write-Host "JARVIS AGENT - DEPLOYMENT SETUP" -ForegroundColor Cyan
Write-Host "=" * 70 -ForegroundColor Cyan

# Check if env.txt exists
if (-not (Test-Path "env.txt")) {
    Write-Host "[-] env.txt not found!" -ForegroundColor Red
    exit 1
}

Write-Host "[+] env.txt found" -ForegroundColor Green

# Check Python
Write-Host "`n[*] Checking Python installation..."
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[+] Python $pythonVersion installed" -ForegroundColor Green
} catch {
    Write-Host "[-] Python not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.13+ from python.org" -ForegroundColor Yellow
    exit 1
}

# Install/upgrade dependencies
Write-Host "`n[*] Installing dependencies..."
pip install -q -r requirements.txt
if ($LASTEXITCODE -eq 0) {
    Write-Host "[+] Dependencies installed" -ForegroundColor Green
} else {
    Write-Host "[!] Some dependencies may have failed" -ForegroundColor Yellow
}

# Verify credentials
Write-Host "`n[*] Verifying credentials..."
$pythonCheck = @"
import os
from dotenv import load_dotenv
load_dotenv()
required = ['LIVEKIT_API_KEY', 'LIVEKIT_API_SECRET', 'LIVEKIT_URL']
missing = [v for v in required if not os.getenv(v)]
if missing:
    print('Missing: ' + str(missing))
    exit(1)
else:
    print('All credentials present')
    exit(0)
"@

python -c $pythonCheck
if ($LASTEXITCODE -eq 0) {
    Write-Host "[+] All credentials configured" -ForegroundColor Green
} else {
    Write-Host "[-] Missing credentials! Update env.txt with:" -ForegroundColor Red
    Write-Host "   - LIVEKIT_API_KEY" -ForegroundColor Yellow
    Write-Host "   - LIVEKIT_API_SECRET" -ForegroundColor Yellow
    Write-Host "   - LIVEKIT_URL" -ForegroundColor Yellow
    exit 1
}

# Test the agent
Write-Host "`n[*] Testing agent import..."
python -c "from agent import Assistant; print('[+] Agent imports successfully')"
if ($LASTEXITCODE -eq 0) {
    Write-Host "[+] Agent is valid" -ForegroundColor Green
} else {
    Write-Host "[-] Agent has errors!" -ForegroundColor Red
    exit 1
}

Write-Host "`n" 
Write-Host "=" * 70 -ForegroundColor Green
Write-Host "[+] DEPLOYMENT READY!" -ForegroundColor Green
Write-Host "=" * 70 -ForegroundColor Green

Write-Host "`nTo start your agent, run:" -ForegroundColor Cyan
Write-Host "  python deploy_livekit.py" -ForegroundColor White
Write-Host "`nOr with LiveKit CLI:" -ForegroundColor Cyan
Write-Host "  livekit-agents dev agent.py" -ForegroundColor White

Write-Host "`nFor more info, see DEPLOYMENT_GUIDE.md" -ForegroundColor Yellow
Write-Host ""
