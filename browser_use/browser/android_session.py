"""Android Browser Session using Chrome DevTools Protocol via ADB."""

import asyncio
import json
import logging
import subprocess
import time
from pathlib import Path
from typing import Any

import aiohttp
from filelock import FileLock
from pydantic import PrivateAttr

from browser_use.browser.session import BrowserSession, CDPSession
from browser_use.browser.profile import BrowserProfile

logger = logging.getLogger(__name__)

# Android-specific configuration
UTILS_FOLDER = "utils"
PORT_MAP_FILE = Path(UTILS_FOLDER) / "device_port_map.json"
PORT_MAP_LOCK = str(PORT_MAP_FILE) + ".lock"
BASE_PORT = 9222

# Create necessary directories
Path(UTILS_FOLDER).mkdir(exist_ok=True)


class AndroidBrowserSession(BrowserSession):
    """
    Android-specific browser session that uses ADB and Chrome DevTools Protocol.
    
    Extends BrowserSession to support Android devices instead of desktop browsers.
    """
    
    # Private attributes for Android-specific data
    _device_id: str | None = PrivateAttr(default=None)
    _devtools_port: int | None = PrivateAttr(default=None)
    
    def __init__(
        self,
        device_id: str | None = None,
        browser_profile: BrowserProfile | None = None,
        **kwargs
    ):
        """
        Initialize Android browser session.
        
        Args:
            device_id: Android device ID (from adb devices). If None, uses first available device.
            browser_profile: Browser configuration profile
            **kwargs: Additional arguments passed to parent BrowserSession
        """
        super().__init__(browser_profile=browser_profile, **kwargs)
        
        # Set private attributes after initialization
        self._device_id = device_id
        self._devtools_port = None
        
    @staticmethod
    def get_connected_devices() -> list[str]:
        """Get list of connected Android devices via ADB."""
        try:
            result = subprocess.run(
                ["adb", "devices"], 
                capture_output=True, 
                text=True, 
                check=True,
                timeout=10
            )
            lines = result.stdout.strip().split('\n')[1:]
            devices = []
            for line in lines:
                if line.strip() and 'device' in line:
                    device_id = line.split()[0]
                    devices.append(device_id)
            return devices
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
            logger.error(f"Failed to get connected devices: {e}")
            return []
    
    def _get_devtools_port(self, device_id: str) -> int:
        """Assign or retrieve a unique port for a device."""
        with FileLock(PORT_MAP_LOCK):
            port_map = {}
            if PORT_MAP_FILE.exists():
                try:
                    port_map = json.loads(PORT_MAP_FILE.read_text())
                except json.JSONDecodeError:
                    logger.warning("Failed to parse port map file. Starting fresh.")
            
            if device_id not in port_map:
                assigned_ports = set(port_map.values())
                port = BASE_PORT
                while port in assigned_ports:
                    port += 1
                port_map[device_id] = port
                PORT_MAP_FILE.write_text(json.dumps(port_map, indent=2))
            
            return port_map[device_id]
    
    def _run_adb_command(self, *args) -> str | None:
        """Run ADB command safely."""
        try:
            cmd = ["adb", "-s", self._device_id] + list(args)
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True, 
                check=True,
                timeout=30
            )
            return result.stdout.strip()
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
            logger.warning(f"ADB command failed: {' '.join(args)} | {e}")
            return None
    
    def _setup_chrome_remote_debugging(self) -> None:
        """Setup Chrome for remote debugging on Android."""
        logger.info(f"[{self._device_id}] Setting up Chrome remote debugging...")
        
        # Force stop Chrome first
        self._run_adb_command("shell", "am", "force-stop", "com.android.chrome")
        time.sleep(2)
        
        # Enable Chrome remote debugging
        self._run_adb_command(
            "shell", "am", "start",
            "-n", "com.android.chrome/com.google.android.apps.chrome.IntentDispatcher",
            "-a", "android.intent.action.VIEW",
            "--ez", "enable-remote-debugging", "true"
        )
    
    def _start_chrome(self, url: str = "about:blank", incognito: bool = True) -> None:
        """Launch Chrome on Android device."""
        logger.info(f"[{self._device_id}] Launching Chrome...")
        
        if incognito:
            self._run_adb_command(
                "shell", "am", "start",
                "-n", "com.android.chrome/com.google.android.apps.chrome.Main",
                "-d", "chrome://incognito",
                "--ez", "create_new_tab", "true"
            )
        else:
            self._run_adb_command(
                "shell", "am", "start",
                "-n", "com.android.chrome/com.google.android.apps.chrome.IntentDispatcher",
                "-a", "android.intent.action.VIEW",
                "-d", url,
                "--ez", "create_new_tab", "true"
            )
        
        logger.info(f"[{self._device_id}] Chrome launched")
    
    def _forward_port(self) -> None:
        """Forward port for DevTools connection."""
        self._run_adb_command(
            "forward", 
            f"tcp:{self._devtools_port}", 
            "localabstract:chrome_devtools_remote"
        )
        logger.info(f"[{self._device_id}] Port {self._devtools_port} forwarded")
    
    async def _wait_for_devtools(self, retries: int = 15, delay: int = 2) -> bool:
        """Wait for DevTools endpoint to be available."""
        url = f"http://localhost:{self._devtools_port}/json/version"
        logger.info(f"Waiting for DevTools on port {self._devtools_port}...")
        
        async with aiohttp.ClientSession() as session:
            for attempt in range(retries):
                try:
                    async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as resp:
                        if resp.status == 200:
                            logger.info("DevTools endpoint is ready")
                            return True
                except Exception as e:
                    logger.debug(f"DevTools connection attempt {attempt + 1} failed: {e}")
                
                await asyncio.sleep(delay)
        
        logger.error("DevTools endpoint not available")
        return False
    
    async def start(self) -> None:
        """
        Start Android browser session.
        
        This sets up Android device, then uses parent's connect() method for CDP initialization.
        """
        try:
            # Get device ID if not provided
            if not self._device_id:
                devices = self.get_connected_devices()
                if not devices:
                    raise RuntimeError(
                        "No Android devices connected. Please connect a device via USB "
                        "and enable USB debugging in Developer Options."
                    )
                self._device_id = devices[0]
                logger.info(f"Using Android device: {self._device_id}")
            
            # Get unique port for this device
            self._devtools_port = self._get_devtools_port(self._device_id)
            
            # Setup and launch Chrome on Android
            self._setup_chrome_remote_debugging()
            await asyncio.sleep(2)
            
            self._start_chrome(incognito=True)
            await asyncio.sleep(3)
            
            # Forward port for CDP connection
            self._forward_port()
            await asyncio.sleep(2)
            
            # Wait for DevTools endpoint to be ready
            if not await self._wait_for_devtools():
                raise RuntimeError("Failed to connect to Chrome DevTools")
            
            # Set CDP URL for parent class to use
            cdp_url = f"http://localhost:{self._devtools_port}"
            self.browser_profile.cdp_url = cdp_url
            logger.info(f"CDP endpoint ready at {cdp_url}")
            
            # Initialize and attach all watchdogs FIRST (critical for event handling)
            # This must happen before connect() so handlers are ready
            await self.attach_all_watchdogs()
            logger.info("Watchdogs attached and ready")
            
            # Use parent's connect() method to properly initialize CDP session
            # This will:
            # 1. Connect to CDP WebSocket
            # 2. Initialize SessionManager
            # 3. Enable auto-attach for targets
            # 4. Set agent_focus to proper CDPSession
            await self.connect(cdp_url=cdp_url)
            
            logger.info(f"✅ Android browser session started on device {self._device_id}")
                
        except Exception as e:
            logger.error(f"Failed to start Android browser session: {e}")
            raise
    
    async def stop(self) -> None:
        """Stop Android browser session and cleanup."""
        try:
            logger.info(f"Stopping Android browser session for device {self._device_id}")
            
            # Call parent's stop to properly cleanup CDP connections
            await super().stop()
            
            # Force stop Chrome on device
            if self._device_id:
                self._run_adb_command("shell", "am", "force-stop", "com.android.chrome")
            
            # Remove port forwarding
            if self._devtools_port:
                self._run_adb_command("forward", "--remove", f"tcp:{self._devtools_port}")
            
            logger.info("Android browser session stopped")
            
        except Exception as e:
            logger.error(f"Error stopping Android browser session: {e}")
    
    async def __aenter__(self):
        """Context manager entry."""
        await self.start()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        await self.stop()
