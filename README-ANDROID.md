# Android Browser Use 🤖📱

AI-powered browser automation for Android devices with real-time streaming. Fork of [browser-use](https://github.com/browser-use/browser-use) adapted to work with Android devices via ADB and Chrome DevTools Protocol.

## ✨ Features

- 🤖 **AI-Powered Automation**: Use Claude, GPT-4, Gemini, or other LLMs to control Android Chrome
- 📱 **Android Device Control**: Direct control via ADB and Chrome DevTools Protocol
- 🔴 **Real-Time Streaming**: Watch agent actions live through web UI
- 🎯 **Task-Based Interface**: Simply describe what you want, the agent figures out how
- 🌐 **Full Browser Actions**: Navigate, click, type, scroll, extract data on Android
- 📊 **Live Activity Monitor**: See agent thinking, planning, and execution in real-time
- 🖼️ **Screenshot Capture**: View device screen captures at each step
- 🔄 **Multi-Step Tasks**: Handle complex workflows automatically

## 🚀 Quick Start

### Prerequisites

1. **Android Device** with USB debugging enabled
2. **ADB** (Android Debug Bridge) installed
3. **Python 3.10+**
4. **LLM API Key** (Anthropic, OpenAI, Google, or Groq)

### Installation

```bash
# Clone the repository
cd custom-browser-use

# Install dependencies
pip install -r requirements-android.txt

# Set your LLM API key
export ANTHROPIC_API_KEY="your-key-here"
# or OPENAI_API_KEY, GOOGLE_API_KEY, etc.
```

### Enable Android USB Debugging

1. Go to **Settings > About Phone**
2. Tap **Build Number** 7 times to enable Developer Options
3. Go to **Settings > Developer Options**
4. Enable **USB Debugging**
5. Connect device via USB and accept debugging prompt

### Verify Device Connection

```bash
adb devices
# Should show your device
```

### Start the Server

```bash
# From the custom-browser-use directory
python api_server.py
```

The server will start on `http://localhost:8000`

### Use the Web UI

1. Open browser to `http://localhost:8000`
2. Enter target URL (e.g., `https://amazon.com`)
3. Describe your task (e.g., "find top 5 Samsung phones under $500")
4. Select LLM provider
5. Click "Start Agent"
6. Watch the magic happen! ✨

## 📖 Usage Examples

### Example 1: Amazon Product Search

```
URL: https://www.amazon.com
Task: fetch me top 5 samsung galaxy smartphones under 50000
```

The agent will:
1. Navigate to Amazon
2. Search for Samsung Galaxy smartphones
3. Apply price filter
4. Extract top 5 products with details
5. Return structured results

### Example 2: Form Filling

```
URL: https://forms.example.com
Task: fill out the contact form with name "John Doe", email "john@example.com", and message "Hello!"
```

### Example 3: Data Extraction

```
URL: https://news.ycombinator.com
Task: extract the top 10 stories with their titles, points, and links
```

## 🏗️ Architecture

### Components

1. **AndroidBrowserSession** (`browser_use/browser/android_session.py`)
   - Manages ADB connection
   - Controls Chrome via CDP
   - Handles port forwarding
   - Applies stealth techniques

2. **API Server** (`api_server.py`)
   - FastAPI backend
   - Job management
   - Server-Sent Events for streaming
   - Device detection

3. **Web UI** (`static/index.html`)
   - Real-time activity monitor
   - Step-by-step visualization
   - Result display
   - Screenshot viewer

4. **Agent System** (from browser-use)
   - LLM integration
   - Action planning
   - State management
   - Error handling

### How It Works

```
User Task → API Server → AndroidBrowserSession → ADB → Chrome on Android
                ↓                                           ↓
              Agent ← ← ← ← ← CDP Connection ← ← ← ← ← ← ←
                ↓
          LLM (Claude/GPT/Gemini)
                ↓
            Actions → BrowserSession → Execute on Android
                ↓
         Stream Events → Web UI (Real-time updates)
```

## 🔧 Configuration

### LLM Providers

Set environment variables:

```bash
# Anthropic (Claude)
export ANTHROPIC_API_KEY="sk-ant-..."

# OpenAI (GPT-4)
export OPENAI_API_KEY="sk-..."

# Google (Gemini)
export GOOGLE_API_KEY="..."

# Groq
export GROQ_API_KEY="..."
```

### Android Device Setup

```python
# Use specific device
from browser_use.browser.android_session import AndroidBrowserSession

session = AndroidBrowserSession(device_id="your-device-id")
```

### Browser Profile Options

```python
from browser_use.browser.profile import BrowserProfile

profile = BrowserProfile(
    headless=False,  # Show browser on device
    disable_security=True,  # For testing
    wait_between_actions=1.0,  # Delay between actions
)
```

## 📱 Supported Actions

All browser-use actions work on Android:

- **Navigation**: `navigate`, `go_back`, `go_forward`
- **Interaction**: `click`, `input_text`, `scroll`
- **Extraction**: `extract_content`, `get_page_info`
- **Tabs**: `open_tab`, `switch_tab`, `close_tab`
- **Files**: `download_file`, `upload_file`
- **Forms**: `select_dropdown`, `check_checkbox`
- **State**: `screenshot`, `wait`, `done`

## 🎯 Use Cases

- 🛒 **E-commerce Testing**: Automate product searches and comparisons
- 📱 **Mobile App Testing**: Test mobile web apps on real devices
- 🔍 **Data Scraping**: Extract data from mobile-optimized sites
- ✅ **Form Automation**: Fill forms on mobile interfaces
- 📊 **Analytics**: Gather mobile user experience data
- 🎮 **Game Testing**: Automate mobile game web interactions

## 🔍 Differences from Original browser-use

### What's Changed

1. **Browser Connection**
   - ❌ Playwright browser launch → ✅ Android ADB + CDP
   - ❌ Desktop Chrome → ✅ Mobile Chrome on Android
   - ❌ Local browser binary → ✅ Device Chrome via USB

2. **Added Components**
   - ✅ `AndroidBrowserSession` class
   - ✅ ADB device management
   - ✅ Port forwarding logic
   - ✅ FastAPI streaming server
   - ✅ Real-time web UI

3. **Preserved Components**
   - ✅ All agent logic (100% same)
   - ✅ All LLM integrations (100% same)
   - ✅ All actions (100% same)
   - ✅ State management (100% same)
   - ✅ Error handling (100% same)

### What's the Same

Everything except the browser connection layer! The AI agent, planning, actions, and logic are **identical** to browser-use.

## 🐛 Troubleshooting

### Device Not Detected

```bash
# Check ADB is installed
adb version

# List devices
adb devices

# Restart ADB server
adb kill-server
adb start-server
```

### Chrome Not Starting

```bash
# Force stop Chrome
adb shell am force-stop com.android.chrome

# Clear Chrome data (caution: loses browsing data)
adb shell pm clear com.android.chrome
```

### Port Already in Use

The system automatically assigns unique ports. If issues persist:

```bash
# Remove port mapping file
rm utils/device_port_map.json
```

### Connection Timeouts

Increase timeouts in `android_session.py`:

```python
async def _wait_for_devtools(self, retries: int = 30, delay: int = 3):
```

## 📚 API Reference

### REST Endpoints

#### POST `/search`
Start a new automation task.

```json
{
  "url": "https://example.com",
  "query": "your task description",
  "llm_provider": "anthropic",
  "max_steps": 30
}
```

#### GET `/stream/{job_id}`
Server-Sent Events stream for real-time updates.

#### GET `/result/{job_id}`
Get job result.

#### GET `/jobs`
List all jobs.

#### GET `/devices`
List connected Android devices.

### Python API

```python
from browser_use import Agent
from browser_use.browser.android_session import AndroidBrowserSession

# Create Android browser session
browser = AndroidBrowserSession()

# Create agent
agent = Agent(
    task="your task here",
    browser_session=browser
)

# Run task
result = await agent.run()
```

## 🤝 Contributing

This is a fork of browser-use. For core functionality improvements, contribute to the [original project](https://github.com/browser-use/browser-use).

For Android-specific features:
1. Fork this repository
2. Create a feature branch
3. Make your changes
4. Test on real Android devices
5. Submit a pull request

## 📄 License

Same as browser-use (MIT License)

## 🙏 Acknowledgments

- **browser-use team**: For the amazing AI browser automation framework
- **Playwright team**: For the browser automation library
- **Anthropic/OpenAI/Google**: For the LLM APIs
- **Android team**: For ADB and Chrome DevTools Protocol

## 📞 Support

- 📖 [Browser-Use Documentation](https://docs.browser-use.com)
- 💬 [Browser-Use Discord](https://discord.gg/browser-use)
- 🐛 [Issue Tracker](https://github.com/browser-use/browser-use/issues)

## 🎬 Demo Video

Coming soon! Will show:
- Device connection
- Live agent execution
- Real-time streaming
- Multi-step tasks on Android

---

**Made with ❤️ by adapting browser-use for Android devices**
