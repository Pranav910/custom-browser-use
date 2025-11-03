# Quick Reference - Android Browser Use

## 🚀 Installation (First Time)

```bash
# Automated (Recommended)
install.bat

# Manual
pip install -r requirements.txt
playwright install chromium
```

## 🔑 Set API Key (Required)

```bash
# PowerShell
$env:ANTHROPIC_API_KEY="sk-ant-your-key"

# CMD
set ANTHROPIC_API_KEY=sk-ant-your-key

# Or use .env file (copy .env.example to .env)
```

## ▶️ Start Server

```bash
# Easy way
start_server.bat

# Or direct
python api_server.py
```

Server runs at: **http://localhost:8000**

## 📱 Android Device Setup

```bash
# 1. Enable USB debugging on device
# 2. Connect via USB
# 3. Check connection
adb devices

# Should show:
# List of devices attached
# ABC123DEF456    device
```

## 🧪 Testing

```bash
# System test
python test_system.py

# Example usage
python example_simple.py
```

## 🌐 Web UI

**URL:** http://localhost:8000

**Tabs:**
- 🎯 **Control Panel** - Start tasks
- 📊 **Live Activity** - Real-time logs
- 📝 **Steps** - Agent actions
- 📄 **Results** - Task results
- 📸 **Screenshots** - Device captures

## 🎮 Using the Web UI

1. Enter **URL** (e.g., https://www.google.com)
2. Enter **Task** (e.g., "search for 'AI' and tell me top result")
3. Select **LLM Provider** (Claude recommended)
4. Set **Max Steps** (default: 30)
5. Click **Start Task**
6. Watch **Live Activity** tab for progress

## 💻 Using Python API

```python
from browser_use.browser import AndroidBrowserSession
from browser_use import Agent
from langchain_anthropic import ChatAnthropic

# Create Android browser session
browser = AndroidBrowserSession(device_id=None)  # Auto-detect

# Create LLM
llm = ChatAnthropic(model="claude-sonnet-4-20250514")

# Create agent
agent = Agent(
    task="Your task here",
    llm=llm,
    browser=browser,
    max_steps=30
)

# Run with callback
async def on_step(step_info):
    print(f"Step {step_info['step']}: {step_info['action']}")

result = await agent.run(on_step_callback=on_step)
print(result)
```

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| **START_HERE.md** | 👈 Start here - Navigation hub |
| **CHECKLIST.md** | ✅ Step-by-step checklist |
| **SETUP.md** | 🔧 Complete setup guide |
| **README-ANDROID.md** | 📖 Full documentation |
| **PROJECT_SUMMARY.md** | 🏗️ Architecture overview |
| **INSTALL_FIX.md** | 🐛 Installation fixes |

## 🐛 Common Issues

### "No module named X"
```bash
pip install -r requirements.txt
```

### "ValidationError: device_id"
```bash
# Fixed! If you still see this, pull latest code
# See PYDANTIC_FIX.md for details
```

### "No devices found"
```bash
# Check connection
adb devices

# Restart ADB
adb kill-server
adb start-server
```

### "Port already in use"
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill process (replace PID)
taskkill /F /PID <PID>
```

### "No API key found"
```bash
# Set environment variable
set ANTHROPIC_API_KEY=your-key

# Or add to .env file
echo ANTHROPIC_API_KEY=your-key >> .env
```

### Chrome not starting on device
```bash
# Force stop Chrome
adb shell am force-stop com.android.chrome

# Start server again
python api_server.py
```

## 🔧 Useful ADB Commands

```bash
# List devices
adb devices

# Check Chrome is running
adb shell ps | findstr chrome

# View device screen
scrcpy  # Requires scrcpy installed

# Take screenshot
adb shell screencap -p /sdcard/screen.png
adb pull /sdcard/screen.png

# Get device info
adb shell getprop ro.product.model
adb shell getprop ro.build.version.release
```

## 🎯 LLM Providers

| Provider | Model | Speed | Cost | Best For |
|----------|-------|-------|------|----------|
| **Anthropic** | Claude Sonnet 4 | ⚡⚡⚡ | 💰💰💰 | **Recommended** - Best quality |
| **OpenAI** | GPT-4o | ⚡⚡ | 💰💰💰 | Complex tasks |
| **Google** | Gemini 2.0 Flash | ⚡⚡⚡⚡ | 💰 | Fast, cheap |
| **Groq** | Llama 3.3 | ⚡⚡⚡⚡⚡ | 💰 | Ultra-fast |

## 📊 Performance Tips

1. **Use Claude Sonnet 4** - Best balance of speed/quality
2. **Limit max_steps** - Start with 10-15 for testing
3. **Clear specific tasks** - Better results with specific instructions
4. **Monitor Live Activity** - Watch agent reasoning in real-time
5. **Use examples** - Check `example_simple.py` for patterns

## 🛑 Stop Server

```bash
# In terminal where server is running
Ctrl+C

# Or kill process
taskkill /F /IM python.exe
```

## 📈 Next Steps

1. ✅ Install dependencies - `install.bat`
2. 📱 Connect Android device
3. 🔑 Set API key
4. ▶️ Start server - `start_server.bat`
5. 🌐 Open http://localhost:8000
6. 🎯 Run first task
7. 📖 Read full docs - `README-ANDROID.md`

---

**💡 Tip:** Keep this file open while using the system!
