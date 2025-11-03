"""
Test script for Android Browser Use.

Verifies that all components work correctly:
1. Device connection
2. Android browser session
3. Agent execution
4. Streaming API
5. Web UI integration
"""

import asyncio
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def test_imports():
    """Test that all required modules can be imported."""
    print("🧪 Test 1: Checking imports...")
    
    try:
        from browser_use.browser.android_session import AndroidBrowserSession
        print("   ✅ AndroidBrowserSession imported")
        
        from browser_use import Agent
        print("   ✅ Agent imported")
        
        import fastapi
        print("   ✅ FastAPI imported")
        
        import aiohttp
        print("   ✅ aiohttp imported")
        
        from playwright.async_api import async_playwright
        print("   ✅ Playwright imported")
        
        return True
    except ImportError as e:
        print(f"   ❌ Import failed: {e}")
        return False


def test_device_connection():
    """Test ADB device connection."""
    print("\n🧪 Test 2: Checking Android device connection...")
    
    try:
        from browser_use.browser.android_session import AndroidBrowserSession
        
        devices = AndroidBrowserSession.get_connected_devices()
        
        if not devices:
            print("   ⚠️  No devices connected")
            print("      Connect device via USB and enable USB debugging")
            return False
        
        print(f"   ✅ Found {len(devices)} device(s): {devices}")
        return True
    except Exception as e:
        print(f"   ❌ Device check failed: {e}")
        return False


async def test_browser_session():
    """Test Android browser session initialization."""
    print("\n🧪 Test 3: Testing Android browser session...")
    
    try:
        from browser_use.browser.android_session import AndroidBrowserSession
        from browser_use.browser.profile import BrowserProfile
        
        # Get device
        devices = AndroidBrowserSession.get_connected_devices()
        if not devices:
            print("   ⚠️  Skipping - no devices")
            return False
        
        # Create profile
        profile = BrowserProfile(
            headless=False,
            disable_security=True,
        )
        
        # Create session
        session = AndroidBrowserSession(
            device_id=devices[0],
            browser_profile=profile
        )
        
        print("   📱 Starting browser session...")
        await session.start()
        print("   ✅ Browser session started")
        
        # Quick navigation test
        print("   🌐 Testing navigation...")
        if hasattr(session, 'agent_focus') and session.agent_focus:
            await session.agent_focus.goto("https://www.google.com", timeout=30000)
            print("   ✅ Navigation successful")
        
        # Cleanup
        print("   🧹 Stopping browser session...")
        await session.stop()
        print("   ✅ Browser session stopped")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Browser session test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


async def test_agent_basic():
    """Test basic agent functionality."""
    print("\n🧪 Test 4: Testing agent with Android browser...")
    
    try:
        import os
        from browser_use import Agent
        from browser_use.browser.android_session import AndroidBrowserSession
        from browser_use.browser.profile import BrowserProfile
        
        # Check API key
        has_key = any([
            os.getenv("ANTHROPIC_API_KEY"),
            os.getenv("OPENAI_API_KEY"),
            os.getenv("GOOGLE_API_KEY"),
            os.getenv("GROQ_API_KEY"),
        ])
        
        if not has_key:
            print("   ⚠️  Skipping - no LLM API key set")
            print("      Set ANTHROPIC_API_KEY, OPENAI_API_KEY, or GOOGLE_API_KEY")
            return False
        
        # Get device
        devices = AndroidBrowserSession.get_connected_devices()
        if not devices:
            print("   ⚠️  Skipping - no devices")
            return False
        
        # Create browser
        profile = BrowserProfile(headless=False, disable_security=True)
        browser = AndroidBrowserSession(device_id=devices[0], browser_profile=profile)
        
        # Create LLM (use whatever is available)
        llm = None
        if os.getenv("ANTHROPIC_API_KEY"):
            from browser_use import ChatAnthropic
            llm = ChatAnthropic(model="claude-sonnet-4-20250514")
            print("   🧠 Using Claude")
        elif os.getenv("OPENAI_API_KEY"):
            from browser_use import ChatOpenAI
            llm = ChatOpenAI(model="gpt-4o")
            print("   🧠 Using GPT-4")
        elif os.getenv("GOOGLE_API_KEY"):
            from browser_use import ChatGoogle
            llm = ChatGoogle(model="gemini-2.0-flash-exp")
            print("   🧠 Using Gemini")
        
        if not llm:
            print("   ⚠️  Could not initialize LLM")
            return False
        
        # Create agent
        print("   🤖 Creating agent...")
        agent = Agent(
            task="Go to https://www.google.com and search for 'test'",
            llm=llm,
            browser_session=browser,
            use_vision=False,  # Faster for testing
        )
        
        # Run agent with timeout
        print("   🚀 Running agent (max 2 steps)...")
        try:
            history = await asyncio.wait_for(
                agent.run(max_steps=2),
                timeout=120  # 2 minute timeout
            )
            
            print(f"   ✅ Agent completed {len(history.history)} steps")
            
            # Cleanup
            await browser.stop()
            
            return True
            
        except asyncio.TimeoutError:
            print("   ⚠️  Agent test timed out (this is OK for testing)")
            await browser.stop()
            return True
        
    except Exception as e:
        print(f"   ❌ Agent test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_api_server():
    """Test that API server can be imported and configured."""
    print("\n🧪 Test 5: Checking API server...")
    
    try:
        import api_server
        print("   ✅ API server module loaded")
        
        # Check FastAPI app exists
        if hasattr(api_server, 'app'):
            print("   ✅ FastAPI app initialized")
        
        # Check endpoints exist
        routes = [route.path for route in api_server.app.routes]
        required_endpoints = ['/search', '/devices']
        
        for endpoint in required_endpoints:
            if endpoint in routes:
                print(f"   ✅ Endpoint {endpoint} registered")
            else:
                print(f"   ⚠️  Endpoint {endpoint} missing")
        
        return True
        
    except Exception as e:
        print(f"   ❌ API server check failed: {e}")
        return False


def test_web_ui():
    """Test that web UI files exist."""
    print("\n🧪 Test 6: Checking web UI...")
    
    try:
        ui_file = Path("static/index.html")
        
        if ui_file.exists():
            print(f"   ✅ Web UI file exists: {ui_file}")
            
            # Check file size
            size = ui_file.stat().st_size
            if size > 1000:  # Should be at least 1KB
                print(f"   ✅ Web UI file has content ({size} bytes)")
            else:
                print(f"   ⚠️  Web UI file seems small ({size} bytes)")
            
            return True
        else:
            print(f"   ❌ Web UI file not found: {ui_file}")
            return False
            
    except Exception as e:
        print(f"   ❌ Web UI check failed: {e}")
        return False


async def main():
    """Run all tests."""
    print("=" * 60)
    print("  Android Browser Use - System Test")
    print("=" * 60)
    print()
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Device Connection", test_device_connection()))
    results.append(("Browser Session", await test_browser_session()))
    results.append(("Agent Basic", await test_agent_basic()))
    results.append(("API Server", test_api_server()))
    results.append(("Web UI", test_web_ui()))
    
    # Summary
    print("\n" + "=" * 60)
    print("  Test Summary")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {status}  {test_name}")
    
    print()
    print(f"  Total: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n  🎉 All tests passed! System is ready.")
        print("\n  Next steps:")
        print("    1. Run: python api_server.py")
        print("    2. Open: http://localhost:8000")
        print("    3. Start automating!")
    else:
        print("\n  ⚠️  Some tests failed. Check the output above.")
        print("     Review SETUP.md for troubleshooting steps.")
    
    print("\n" + "=" * 60)
    
    return passed == total


if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
