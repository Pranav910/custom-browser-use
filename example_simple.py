"""
Simple example: Android browser automation with streaming.

This script demonstrates how to use the Android Browser Use agent
to automate tasks on an Android device.
"""

import asyncio
import os
from browser_use import Agent, ChatAnthropic
from browser_use.browser.android_session import AndroidBrowserSession
from browser_use.browser.profile import BrowserProfile


async def main():
    print("🤖 Android Browser Use - Simple Example")
    print("=" * 50)
    
    # Check for API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("⚠️  Warning: ANTHROPIC_API_KEY not set")
        print("   Set it with: export ANTHROPIC_API_KEY='your-key'")
        return
    
    # List connected devices
    devices = AndroidBrowserSession.get_connected_devices()
    if not devices:
        print("❌ No Android devices connected!")
        print("   1. Connect device via USB")
        print("   2. Enable USB debugging")
        print("   3. Run: adb devices")
        return
    
    print(f"✅ Found {len(devices)} device(s): {devices}")
    print()
    
    # Create browser profile
    browser_profile = BrowserProfile(
        headless=False,  # Show browser on device
        disable_security=True,  # For testing
        wait_between_actions=1.0,  # Smooth actions
    )
    
    # Create Android browser session
    print("📱 Initializing Android browser session...")
    browser = AndroidBrowserSession(
        device_id=devices[0],  # Use first device
        browser_profile=browser_profile
    )
    
    # Initialize LLM
    print("🧠 Initializing Claude...")
    llm = ChatAnthropic(model="claude-sonnet-4-20250514")
    
    # Create agent with callback for streaming
    async def on_step(browser_state, model_output, step_num):
        """Callback to see agent progress."""
        print(f"\n📍 Step {step_num}")
        if model_output:
            if model_output.current_state.thinking:
                print(f"   💭 Thinking: {model_output.current_state.thinking[:100]}...")
            if model_output.current_state.next_goal:
                print(f"   🎯 Goal: {model_output.current_state.next_goal}")
            if model_output.action:
                for action in model_output.action:
                    action_data = action.model_dump(exclude_unset=True)
                    action_name = next(iter(action_data.keys()))
                    print(f"   ▶️  Action: {action_name}")
    
    # Define your task
    task = "Go to https://www.amazon.com and find top 5 Samsung Galaxy smartphones"
    
    print(f"\n🎯 Task: {task}")
    print("\n" + "=" * 50)
    print("🚀 Starting agent execution...")
    print("=" * 50 + "\n")
    
    # Create agent
    agent = Agent(
        task=task,
        llm=llm,
        browser_session=browser,
        register_new_step_callback=on_step,
        use_vision=True,
        max_actions_per_step=5,
    )
    
    try:
        # Run the agent
        history = await agent.run(max_steps=30)
        
        # Display results
        print("\n" + "=" * 50)
        print("✅ Task Completed!")
        print("=" * 50 + "\n")
        
        final_result = history.final_result()
        success = history.is_successful()
        
        print(f"📊 Success: {success}")
        print(f"📝 Steps: {len(history.history)}")
        print(f"\n📄 Final Result:\n{final_result}\n")
        
        if history.errors():
            print("⚠️  Errors encountered:")
            for i, error in enumerate(history.errors()):
                if error:
                    print(f"   {i+1}. {error}")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Task interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
    finally:
        # Cleanup
        print("\n🧹 Cleaning up...")
        await browser.stop()
        print("✨ Done!")


if __name__ == "__main__":
    asyncio.run(main())
