# ✅ STEP-BY-STEP GUIDE TO CONNECT TO JARVIS AGENT

## **Prerequisites**
- ✅ Agent running: `python agent.py`
- ✅ All dependencies installed
- ✅ LiveKit credentials configured in `env.txt`

---

## **CONNECTION METHODS**

### **METHOD 1: Simple Web-Based Connection (Recommended)**

#### Step 1: Access LiveKit Console
1. Go to: **https://cloud.livekit.io**
2. Login with your account
3. Select your workspace/room
4. Your room should appear if agent is connected

#### Step 2: Create a Test Room
```
Room Name: jarvis-room
```

#### Step 3: Access from Web
- Use LiveKit's web demo or your own web client
- Enter credentials from env.txt
- Click "Join Room"

---

### **METHOD 2: Python CLI Command**

Once livekit-agents is properly installed, run:
```powershell
livekit-agents dev agent.py
```

**What this does:**
- Starts the agent in development mode
- Exposes it locally for testing
- Shows real-time logs

---

### **METHOD 3: Direct Python Script (What we tried)**

We created `connect_to_agent.py` which should work once LiveKit is properly configured.

**Common issues:**
- 401 Unauthorized error = Token generation or credentials issue
- Connection refused = Agent not running
- Network timeout = LiveKit server unreachable

---

## **VERIFICATION STEPS**

### 1️⃣ Check if Agent is Running
```powershell
# In terminal 1, you should see:
# 🚀 Agent is now running and listening for connections!
python agent.py
```

### 2️⃣ Verify Credentials
Edit `env.txt` and confirm:
```
LIVEKIT_API_KEY=APImxaPcCJv2fqM
LIVEKIT_API_SECRET=StMjcpfa2X4YB4Iy2nSlyezkWvEebR8HsQZgYY7R1QmB
LIVEKIT_URL=wss://jarvis-b2ik6kow.livekit.cloud
```

### 3️⃣ Test Token Generation
```powershell
python -c "from livekit import api; import os; from dotenv import load_dotenv; load_dotenv('env.txt'); key=os.getenv('LIVEKIT_API_KEY'); secret=os.getenv('LIVEKIT_API_SECRET'); at = api.AccessToken(key, secret); at.identity='test'; print('✅ Token generated'); print(at.to_jwt())"
```

---

## **RECOMMENDED SETUP**

### Terminal 1 (Keep Running):
```powershell
python agent.py
```

### Terminal 2 (New Terminal - Try Connection):
```powershell
python connect_to_agent.py
```

Or use the web console at: **https://cloud.livekit.io**

---

## **WHAT HAPPENS WHEN CONNECTED**

✅ You see in Terminal 2:
```
🎉 Connected to Jarvis Agent!
🎤 Agent is ready to interact
📍 Room ID: jarvis-room
```

✅ You can then:
- Speak to the agent (if using web client with mic)
- Send text messages
- Control system functions
- Get responses from agent

---

## **TROUBLESHOOTING**

| Issue | Solution |
|-------|----------|
| **401 Unauthorized** | Check LIVEKIT_API_KEY & LIVEKIT_API_SECRET in env.txt |
| **Connection Refused** | Make sure `python agent.py` is running in Terminal 1 |
| **Module Not Found** | Run `pip install -r requirements.txt` |
| **Port Already in Use** | Kill previous agent process or use different port |
| **Timeout** | Check if LiveKit server URL is correct and accessible |

---

## **QUICK CHECKLIST**

- [ ] Terminal 1: `python agent.py` running (shows: "🚀 Agent is now running...")
- [ ] Terminal 2: Run `python connect_to_agent.py` OR go to web console
- [ ] Check env.txt has correct LIVEKIT credentials
- [ ] If web console, verify room name matches (jarvis-room)
- [ ] If still failing, check LiveKit server status/uptime

---

**Status:** Ready to connect! Try one of the methods above.
