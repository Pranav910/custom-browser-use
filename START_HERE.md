# 🚀 Getting Started - Pick Your Path

Choose how you want to get started with Android Browser Use:

---

## 🏃 Quick Start (5 minutes)

**Just want to see it work?**

1. ✅ Install: `install.bat` (or `pip install -r requirements.txt`)
2. ✅ Connect Android device via USB
3. ✅ Enable USB debugging (Settings → Developer Options)
4. ✅ Set API key: `set ANTHROPIC_API_KEY=your-key`
5. ✅ Run: `start_server.bat` (or `python api_server.py`)
6. ✅ Open: http://localhost:8000
7. ✅ Start automating! 🎉

**→ Follow [CHECKLIST.md](CHECKLIST.md) for step-by-step guide**
**→ See [QUICK_REF.md](QUICK_REF.md) for command reference**

---

## 📚 Complete Setup (15 minutes)

**Want full understanding and setup?**

1. Read [SETUP.md](SETUP.md) - Complete setup guide with troubleshooting
2. Run `python test_system.py` - Verify everything works
3. Read [README-ANDROID.md](README-ANDROID.md) - Full documentation
4. Try `python example_simple.py` - Python API example

---

## 🏗️ Architecture Deep Dive

**Want to understand how it works?**

Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for:
- Complete architecture overview
- Component descriptions
- Data flow diagrams
- Code organization
- Future enhancements

---

## 🎯 Use Cases & Examples

### E-commerce
```
URL: https://www.amazon.com
Task: find top 5 Samsung Galaxy smartphones under $500 with ratings
```

### Data Extraction
```
URL: https://news.ycombinator.com
Task: extract top 10 stories with titles, points, and links
```

### Form Filling
```
URL: https://forms.example.com
Task: fill contact form with name "John Doe" and email "john@example.com"
```

### Product Comparison
```
URL: https://www.flipkart.com
Task: compare prices of iPhone 15 and Samsung Galaxy S24
```

---

## 📖 Documentation Index

| Document | Purpose | Time |
|----------|---------|------|
| **QUICK_REF.md** | 💡 Quick reference & commands | 2 min |
| **CHECKLIST.md** | ✅ Step-by-step checklist | 5 min |
| **SETUP.md** | 🔧 Complete setup guide | 15 min |
| **README-ANDROID.md** | 📖 Full documentation | 30 min |
| **PROJECT_SUMMARY.md** | 🏗️ Architecture overview | 20 min |
| **INSTALL_FIX.md** | 🐛 Installation troubleshooting | 5 min |
| This file | 🧭 Navigation hub | 2 min |

---

## 🔧 Quick Commands

```bash
# Installation (first time)
install.bat                  # Automated install

# Check devices
adb devices

# Test system
python test_system.py

# Start server
start_server.bat             # Easy way
python api_server.py         # Or direct

# Run example
python example_simple.py

# Fix issues
adb kill-server
adb start-server
```

**💡 See [QUICK_REF.md](QUICK_REF.md) for complete command reference**

---

## 🆘 Help & Support

**Having issues?**

1. ✅ Check **[QUICK_REF.md](QUICK_REF.md)** for common solutions
2. ✅ Run `python test_system.py` to diagnose
3. ✅ Check **[INSTALL_FIX.md](INSTALL_FIX.md)** for dependency issues
4. ✅ Check **[SETUP.md](SETUP.md)** troubleshooting section
5. ✅ Verify device connection: `adb devices`
6. ✅ Verify API key is set: `echo %ANTHROPIC_API_KEY%`

**Common Issues:**

- **No devices**: Enable USB debugging on device
- **Import errors**: Run `pip install -r requirements-android.txt`
- **API key missing**: Set in same terminal as server
- **Chrome won't start**: Run `adb shell am force-stop com.android.chrome`

---

## 🎓 Learning Path

### Beginner
1. Follow **CHECKLIST.md** → Get it running
2. Try the web UI → http://localhost:8000
3. Test with Google search task
4. Read **SETUP.md** → Understand setup

### Intermediate
1. Run **example_simple.py** → Learn Python API
2. Read **README-ANDROID.md** → Learn all features
3. Try complex tasks → E-commerce, forms, etc.
4. Explore code → See how it works

### Advanced
1. Read **PROJECT_SUMMARY.md** → Understand architecture
2. Modify **android_session.py** → Custom device handling
3. Extend **api_server.py** → Add custom endpoints
4. Study browser-use docs → Deep dive into agent system

---

## 🌟 What's Included

```
custom-browser-use/
├── 📱 Android Browser Session (CDP via ADB)
├── 🤖 AI Agent System (Claude/GPT-4/Gemini)
├── 🌐 Streaming API Server (FastAPI + SSE)
├── 🎨 Real-Time Web UI (Beautiful interface)
├── 📚 Complete Documentation
├── 🧪 Test Suite
└── 💡 Examples
```

---

## 🎯 Success Criteria

You're ready when:
- ✅ `python test_system.py` shows all tests passing
- ✅ Web UI shows connected device
- ✅ Agent successfully completes a simple task
- ✅ Live activity stream shows real-time updates

---

## 🚀 Start Here

**→ New to Android Browser Use?**
Start with **[CHECKLIST.md](CHECKLIST.md)**

**→ Want complete setup?**
Read **[SETUP.md](SETUP.md)**

**→ Need full documentation?**
Check **[README-ANDROID.md](README-ANDROID.md)**

**→ Want to understand architecture?**
See **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)**

---

## 📞 Quick Links

- **Web UI**: http://localhost:8000 (after starting server)
- **API Docs**: http://localhost:8000/docs (FastAPI auto-generated)
- **Browser-Use Docs**: https://docs.browser-use.com
- **Browser-Use GitHub**: https://github.com/browser-use/browser-use

---

**Ready? Pick your path above and start automating! 🎉**
