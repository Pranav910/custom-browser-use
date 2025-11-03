"""
Compatibility patches for Android Browser Use.

This module ensures AndroidBrowserSession works seamlessly with
the existing browser-use infrastructure.
"""

from browser_use.browser import BrowserSession
from browser_use.browser.android_session import AndroidBrowserSession

# Export AndroidBrowserSession as an alternative to BrowserSession
__all__ = ['AndroidBrowserSession', 'create_android_browser']


def create_android_browser(device_id: str | None = None, **kwargs) -> AndroidBrowserSession:
    """
    Convenience function to create an Android browser session.
    
    Args:
        device_id: Android device ID. If None, uses first available device.
        **kwargs: Additional arguments passed to AndroidBrowserSession
        
    Returns:
        AndroidBrowserSession instance
        
    Example:
        ```python
        from browser_use.browser.compat import create_android_browser
        
        browser = create_android_browser()
        await browser.start()
        ```
    """
    return AndroidBrowserSession(device_id=device_id, **kwargs)


# Monkey-patch: Add convenience method to BrowserSession for Android detection
def is_android_session(session: BrowserSession) -> bool:
    """Check if a browser session is an Android session."""
    return isinstance(session, AndroidBrowserSession)


# Add method to BrowserSession class
BrowserSession.is_android = lambda self: is_android_session(self)
