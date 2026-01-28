# 🚀 Jarvis Agent - Online Deployment Guide

## Prerequisites

You need:
1. **LiveKit Account** - Free tier available at https://livekit.io
2. **API Keys** - Google, OpenAI, Weather (optional but recommended)
3. **Docker** (optional, for containerized deployment)
4. **Python 3.13+** or Docker installed

---

## Step 1: Create LiveKit Account & Get Credentials

### Option A: Use LiveKit Cloud (Recommended)
1. Go to https://livekit.io/cloud
2. Sign up for free account
3. Create a new project
4. Get your credentials:
   - **LIVEKIT_API_KEY** - Copy from dashboard
   - **LIVEKIT_API_SECRET** - Copy from dashboard
   - **LIVEKIT_URL** - Copy your room URL (e.g., `wss://your-room.livekit.cloud`)

### Option B: Self-Host LiveKit (Advanced)
```bash
docker run --rm -it -p 7880:7880 -p 7881:7881 -p 7882:7882/udp \
  livekit/livekit-server \
  --dev --config /etc/livekit.conf
```

---

## Step 2: Update env.txt

```
# Replace with your actual values
LIVEKIT_API_KEY=your_api_key_here
LIVEKIT_API_SECRET=your_api_secret_here
LIVEKIT_URL=wss://your-room.livekit.cloud

Google_api_key=your_google_key
OpenAI_api_key=your_openai_key
weather_api_key=your_weather_key
GOOGLE_SEARCH_API_KEY=your_search_key
SEARCH_ENGINE_ID=your_search_engine_id
```

---

## Step 3: Deploy the Agent

### Option 1: Run Locally (Development)
```bash
cd "c:\Users\Hehanth\OneDrive\Documents\operation jarvis"
python deploy_livekit.py
```

### Option 2: Run with LiveKit CLI (Recommended)
```bash
pip install livekit-agents
livekit-agents dev agent.py
```

### Option 3: Deploy to Cloud (Docker)

#### On Linux/Mac:
```bash
# Build and run
docker-compose up --build

# Or run in background
docker-compose up -d
```

#### On Windows:
```powershell
docker-compose up --build
```

#### Deploy to AWS/Google Cloud/Azure:
```bash
# Push to container registry
docker build -t your-registry/jarvis-agent:latest .
docker push your-registry/jarvis-agent:latest

# Deploy on your cloud platform
# (Instructions vary by platform)
```

### Option 4: Deploy to Render, Heroku, or Railway

#### Render.com (Free Tier Available)
1. Push code to GitHub
2. Connect to Render.com
3. Create new Web Service
4. Set environment variables (LIVEKIT_API_KEY, etc.)
5. Deploy

#### Railway.app
```bash
railway link  # Connect to Railway
railway up    # Deploy
```

---

## Step 4: Verify Deployment

```bash
# Check if agent is running
curl https://your-livekit-url/health

# View logs
docker-compose logs -f
```

---

## Production Checklist

- [ ] LiveKit credentials configured in env.txt
- [ ] All API keys added (Google, OpenAI, Weather)
- [ ] Tested locally before deployment
- [ ] Docker image builds successfully
- [ ] Environment variables set in cloud platform
- [ ] Logging configured for monitoring
- [ ] Health checks enabled
- [ ] Auto-restart policy configured
- [ ] Backup/restore plan in place
- [ ] Error alerting configured

---

## Troubleshooting

### Problem: Connection Refused
```
Error: Failed to connect to LiveKit
```
**Solution:**
- Verify LIVEKIT_URL is correct
- Check LIVEKIT_API_KEY and SECRET
- Ensure firewall allows WebSocket connections

### Problem: Agent Not Responding
```
Agent is online but not responding to calls
```
**Solution:**
- Check agent logs: `docker-compose logs jarvis-agent`
- Verify entrypoint function is configured
- Check if room connection is established

### Problem: Out of Memory
```
MemoryError: Unable to allocate memory
```
**Solution:**
- Increase container memory limit
- Optimize audio processing
- Reduce number of concurrent connections

---

## Monitoring & Logging

### View Real-time Logs
```bash
docker-compose logs -f --tail=100
```

### Setup Cloud Logging (AWS CloudWatch)
```bash
docker-compose config | grep logging
```

### Health Check Endpoint
```python
# Add to agent.py
@app.get("/health")
async def health_check():
    return {"status": "healthy", "agent": "jarvis"}
```

---

## Scaling the Agent

### Multiple Instances
```yaml
# docker-compose.yml
services:
  jarvis-agent-1:
    # ... config ...
  jarvis-agent-2:
    # ... config ...
  jarvis-agent-3:
    # ... config ...
```

### Load Balancing
Use Nginx or cloud load balancer to distribute traffic

---

## Cost Optimization

1. **LiveKit Pricing**: ~$0.03/minute for voice
2. **API Costs**:
   - Google: Free tier = 100 calls/day
   - Weather: Free tier available
   - OpenAI: ~$0.001-0.01 per call
3. **Infrastructure**:
   - Free tier (Render, Railway): $0/month (limited)
   - AWS t3.micro: ~$0.0104/hour
   - Google Cloud: Similar pricing

**Tip**: Use caching and rate limiting to reduce API calls

---

## Next Steps

1. Deploy agent to cloud ✅
2. Set up monitoring dashboard
3. Configure alerts for errors
4. Create backup/restore procedure
5. Document your custom tools
6. Set up CI/CD pipeline

---

## Support

- **LiveKit Docs**: https://docs.livekit.io
- **Agent Framework**: https://docs.livekit.io/agents
- **GitHub Issues**: Create issue in project repo

---

**Your Jarvis Agent is ready for production! 🚀**
