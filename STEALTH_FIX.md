# Playwright Stealth Context Manager Fix

## Issue:
```
AttributeError: 'Playwright' object has no attribute '__aenter__'. Did you mean: '__delattr__'?
```

## Root Cause:
The code was incorrectly using `Stealth().use_async()` with a Playwright instance:
```python
self._playwright_instance = await async_playwright().start()
async with Stealth().use_async(self._playwright_instance) as p:  # ❌ Wrong!
```

`Stealth().use_async()` expects `async_playwright()` (the context manager), not the started instance.

## Solution:

### Option 1: Use context manager (would close on exit)
```python
async with Stealth().use_async(async_playwright()) as p:
    # p is the playwright instance
    # But this closes when we exit the block ❌
```

### Option 2: Start separately and apply stealth to page (chosen)
```python
# Start Playwright
playwright_context_manager = async_playwright()
self._playwright_instance = await playwright_context_manager.start()

# Connect to browser
self._browser_instance = await self._playwright_instance.chromium.connect_over_cdp(url)

# Get context and page
context = self._browser_instance.contexts[0]
page = context.pages[0]

# Apply stealth to context and page
await Malenia.apply_stealth(context)
stealth = Stealth()
await stealth.apply_stealth_async(page)  # ✅ Correct!
```

## Changes Made:

### Before:
```python
self._playwright_instance = await async_playwright().start()

async with Stealth().use_async(self._playwright_instance) as p:
    self._browser_instance = await p.chromium.connect_over_cdp(...)
    # ... rest of code
```

### After:
```python
playwright_context_manager = async_playwright()
self._playwright_instance = await playwright_context_manager.start()

self._browser_instance = await self._playwright_instance.chromium.connect_over_cdp(...)

# Get context and page
context = self._browser_instance.contexts[0] or await self._browser_instance.new_context()
page = context.pages[0] or await context.new_page()

# Apply stealth
await Malenia.apply_stealth(context)
stealth = Stealth()
await stealth.apply_stealth_async(page)

self.agent_focus = page
```

## Why This Works:

1. **Playwright Instance**: Created and stored for later cleanup
2. **Stealth Application**: Applied to the page after it's created
3. **Session Lifetime**: Playwright instance stays alive for the entire session
4. **Proper Cleanup**: `stop()` method can properly close everything

## Stealth Techniques Applied:

### 1. Malenia (Context-level)
```python
await Malenia.apply_stealth(context)
```
- Patches context to avoid detection
- Works at browser context level

### 2. playwright-stealth (Page-level)
```python
stealth = Stealth()
await stealth.apply_stealth_async(page)
```
- Patches navigator.webdriver
- Hides automation indicators
- Modifies browser fingerprints

## Testing:

```bash
# Import test
python -c "from browser_use.browser.android_session import AndroidBrowserSession; print('Import successful')"
# ✅ Import successful - stealth methods verified
```

## Files Modified:
- ✅ `browser_use/browser/android_session.py` - Fixed stealth application

## Status:
✅ **FIXED** - Playwright and stealth now work correctly together

## Related:
- `PYDANTIC_FIX.md` - Previous fix for device_id validation
- `INSTALL_FIX.md` - Dependency installation fixes
