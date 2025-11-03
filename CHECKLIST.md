# 🚀 Quick Start Checklist

Use this checklist to get your Android Browser Use system running in minutes!

## Prerequisites ✅

- [ ] **Windows Computer** (you're already on Windows)
- [ ] **Python 3.10+** installed
  ```bash
  python --version
  ```
- [ ] **ADB (Android Debug Bridge)** installed and in PATH
  ```bash
  adb version
  ```
- [ ] **Android Device** with Chrome installed
- [ ] **USB Cable** to connect device

## Device Setup 📱

- [ ] Go to **Settings → About Phone**
- [ ] Tap **Build Number** 7 times (enables Developer Options)
- [ ] Go to **Settings → Developer Options**
- [ ] Enable **USB Debugging**
- [ ] Connect device via USB
- [ ] Accept **USB debugging** prompt on device
- [ ] Verify connection:
  ```bash
  adb devices
  # Should show: <device-id>    device
  ```

## Installation 📦

- [ ] Navigate to project directory:
  ```bash
  cd "D:\Github\work\searchlook testing platform\custom-browser-use"
  ```

- [ ] Install Python dependencies:
  ```bash
  pip install -r requirements-android.txt
  ```

- [ ] Install Playwright browsers:
  ```bash
  playwright install chromium
  ```

## API Key Setup 🔑

Choose ONE and set the API key:

### Option A: Anthropic Claude (Recommended)
- [ ] Get API key from: https://console.anthropic.com/
- [ ] Set environment variable:
  ```powershell
  # PowerShell
  $env:ANTHROPIC_API_KEY="sk-ant-your-key-here"
  ```
  OR
  ```cmd
  # CMD
  set ANTHROPIC_API_KEY=sk-ant-your-key-here
  ```

### Option B: OpenAI GPT-4
- [ ] Get API key from: https://platform.openai.com/api-keys
- [ ] Set environment variable:
  ```powershell
  $env:OPENAI_API_KEY="sk-your-key-here"
  ```

### Option C: Google Gemini
- [ ] Get API key from: https://makersuite.google.com/app/apikey
- [ ] Set environment variable:
  ```powershell
  $env:GOOGLE_API_KEY="your-key-here"
  ```

## Testing 🧪

- [ ] Run system test:
  ```bash
  python test_system.py
  ```
- [ ] Verify all tests pass (should see "🎉 All tests passed!")

## Launch Server 🌐

### Option A: Using Batch File (Easiest)
- [ ] Double-click `start_server.bat`
- [ ] Server starts at: http://localhost:8000

### Option B: Using Python
- [ ] Run in terminal:
  ```bash
  python api_server.py
  ```
- [ ] Server starts at: http://localhost:8000

## Use Web UI 🎨

- [ ] Open browser to: **http://localhost:8000**
- [ ] Verify device shows as connected (bottom of control panel)
- [ ] Enter task details:
  - **URL**: `https://www.google.com`
  - **Task**: `search for "test" and tell me the first result`
  - **LLM Provider**: Select your provider
  - **Max Steps**: `10`
- [ ] Click **"🚀 Start Agent"**
- [ ] Watch real-time execution in Live Activity tab! ✨

## First Task Success ✅

You should see:
- [ ] Device connects successfully
- [ ] Browser launches on Android device
- [ ] Agent navigates to Google
- [ ] Agent performs search
- [ ] Live activity logs appear in real-time
- [ ] Steps show up in Steps tab
- [ ] Final result appears in Results tab

## Troubleshooting 🔧

If something doesn't work:

### Device Not Detected
- [ ] Check USB cable is data cable (not charge-only)
- [ ] Re-enable USB debugging on device
- [ ] Run: `adb kill-server` then `adb start-server`

### Import Errors
- [ ] Reinstall dependencies: `pip install --upgrade -r requirements-android.txt`
- [ ] Check Python version: `python --version` (should be 3.10+)

### API Key Not Found
- [ ] Verify key is set: `echo %ANTHROPIC_API_KEY%`
- [ ] Set it again in the same terminal where you run the server

### Chrome Won't Start
- [ ] Force stop Chrome: `adb shell am force-stop com.android.chrome`
- [ ] Restart the agent

### Still Having Issues?
- [ ] Read **SETUP.md** for detailed troubleshooting
- [ ] Read **README-ANDROID.md** for full documentation
- [ ] Run `python test_system.py` to diagnose issues

## Next Steps 🎯

Once everything works:

### Try More Complex Tasks
- [ ] Amazon product search:
  - URL: `https://www.amazon.com`
  - Task: `find top 5 Samsung Galaxy phones under $500`

- [ ] Data extraction:
  - URL: `https://news.ycombinator.com`
  - Task: `extract top 10 stories with titles and points`

### Python API
- [ ] Run example script: `python example_simple.py`
- [ ] Read code to understand Python API
- [ ] Create your own automation scripts

### Explore Documentation
- [ ] Read **README-ANDROID.md** for features
- [ ] Read **PROJECT_SUMMARY.md** for architecture
- [ ] Check browser-use docs: https://docs.browser-use.com

## 🎉 Success!

If you've completed all steps above, you now have:
- ✅ Fully functional Android browser automation
- ✅ AI-powered task execution
- ✅ Real-time streaming and monitoring
- ✅ Beautiful web interface
- ✅ Production-ready system

**Happy Automating! 🤖**

---

### Quick Reference Commands

```bash
# Check devices
adb devices

# Start server
python api_server.py

# Run test
python test_system.py

# Run example
python example_simple.py

# Force stop Chrome
adb shell am force-stop com.android.chrome

# Restart ADB
adb kill-server
adb start-server
```

### Important URLs

- **Web UI**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (FastAPI auto-generated)
- **Health Check**: http://localhost:8000/devices

### Default Ports

- **API Server**: 8000
- **Android CDP**: 9222+ (auto-assigned per device)

---

**Print this checklist and check items off as you complete them!**
