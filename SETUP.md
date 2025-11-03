# Quick Setup Guide - Android Browser Use

## 🚀 Get Started in 5 Minutes

### Step 1: Prerequisites ✅

Install these before starting:

**1. Python 3.10+**
```bash
python --version  # Should show 3.10 or higher
```

**2. ADB (Android Debug Bridge)**
- Download: https://developer.android.com/tools/releases/platform-tools
- Extract and add to PATH
- Verify: `adb version`

**3. Android Device**
- Any Android phone/tablet with Chrome installed
- USB cable to connect to computer

### Step 2: Enable USB Debugging 📱

On your Android device:

1. **Settings → About Phone**
2. Tap **Build Number** 7 times
3. Go back to **Settings → Developer Options**
4. Enable **USB Debugging**
5. Connect device via USB
6. Accept USB debugging prompt on device

Verify connection:
```bash
adb devices
# Should show: <device-id>    device
```

### Step 3: Install Dependencies 📦

```bash
# Navigate to project directory
cd "D:\Github\work\searchlook testing platform\custom-browser-use"

# Install Python dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

**Note:** The `requirements.txt` file includes all necessary dependencies:
- browser-use core framework (bubus, aiohttp, pydantic, etc.)
- LLM providers (anthropic, openai, google-genai, groq, ollama)
- Browser automation (playwright, playwright-stealth, cdp-use)
- API server (fastapi, uvicorn, sse-starlette)
- Android support (filelock for device management)

### Step 4: Set API Key 🔑

Choose one LLM provider and set the API key:

**Option A: Anthropic Claude (Recommended)**
```bash
# Windows (PowerShell)
$env:ANTHROPIC_API_KEY="sk-ant-your-key-here"

# Windows (CMD)
set ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Option B: OpenAI GPT-4**
```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY="sk-your-key-here"

# Windows (CMD)
set OPENAI_API_KEY=sk-your-key-here
```

**Option C: Google Gemini**
```bash
# Windows (PowerShell)
$env:GOOGLE_API_KEY="your-key-here"

# Windows (CMD)
set GOOGLE_API_KEY=your-key-here
```

### Step 5: Start the Server 🌐

**Option A: Using Batch File (Easiest)**
```bash
# Double-click or run:
start_server.bat
```

**Option B: Using Python**
```bash
python api_server.py
```

Server starts at: **http://localhost:8000**

### Step 6: Use the Web UI 🎨

1. Open browser to `http://localhost:8000`
2. You should see connected devices at the bottom
3. Enter task details:
   - **URL**: `https://www.amazon.com`
   - **Task**: `find top 5 Samsung Galaxy smartphones`
   - **LLM**: Choose your provider
   - **Max Steps**: `30`
4. Click **"🚀 Start Agent"**
5. Watch real-time execution! ✨

### Step 7: Run Example Script 🐍

Try the Python example:

```bash
python example_simple.py
```

This runs a direct agent without the web UI.

---

## 🎯 Quick Test Task

Try this to verify everything works:

**URL**: `https://www.google.com`
**Task**: `search for "browser automation" and tell me the first result title`

Expected: Agent navigates to Google, searches, and extracts the title.

---

## 🐛 Troubleshooting

### "No Android devices connected"

```bash
# Check USB cable and connection
adb devices

# Restart ADB
adb kill-server
adb start-server

# Re-enable USB debugging on device
```

### "Module not found" errors

```bash
# Reinstall dependencies
pip install --upgrade -r requirements-android.txt
```

### "API key not set" warning

```bash
# Verify key is set
echo %ANTHROPIC_API_KEY%  # CMD
echo $env:ANTHROPIC_API_KEY  # PowerShell

# Set it again if empty
```

### Chrome not starting on device

```bash
# Force stop Chrome
adb shell am force-stop com.android.chrome

# Restart the agent
```

### Port conflicts

```bash
# Delete port mapping
del utils\device_port_map.json

# Restart server
```

---

## 📚 Next Steps

### Learn More
- Read full **README-ANDROID.md**
- Check **example_simple.py** for code examples
- Explore original browser-use docs: https://docs.browser-use.com

### Try Advanced Tasks
- Multi-step e-commerce flows
- Form filling automation
- Data extraction from mobile sites
- Cross-app navigation

### Customize
- Modify **api_server.py** for custom endpoints
- Adjust **android_session.py** for device-specific tweaks
- Extend actions in **browser_use/tools/**

---

## ✅ Success Checklist

Before asking for help, verify:

- [ ] Python 3.10+ installed
- [ ] ADB installed and in PATH
- [ ] Android device connected (`adb devices` shows device)
- [ ] USB debugging enabled on device
- [ ] Chrome installed on device
- [ ] API key set for at least one LLM
- [ ] Dependencies installed (`pip install -r requirements-android.txt`)
- [ ] Server starts without errors
- [ ] Web UI loads at http://localhost:8000

---

## 🆘 Still Need Help?

1. Check the **README-ANDROID.md** for detailed docs
2. Review error messages carefully
3. Try the troubleshooting steps above
4. Check browser-use Discord: https://discord.gg/browser-use
5. Open an issue with:
   - Error message
   - Steps to reproduce
   - Device model
   - Python version
   - ADB version

---

**Happy Automating! 🎉**
