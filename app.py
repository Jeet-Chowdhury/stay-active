import pyautogui
import time
import random
import platform
import subprocess

# Fail-safe: move mouse to top-left corner to stop script instantly
pyautogui.FAILSAFE = True

# Interval between activity simulations
INTERVAL_SECONDS = 30  # every 30 seconds

# Detect operating system
IS_WINDOWS = platform.system() == "Windows"
IS_MAC = platform.system() == "Darwin"
IS_LINUX = platform.system() == "Linux"


def prevent_system_idle():
    """Prevent system from going idle - works on Windows, Mac, and Linux."""
    if IS_WINDOWS:
        try:
            import ctypes
            ES_CONTINUOUS = 0x80000000
            ES_SYSTEM_REQUIRED = 0x00000001
            ES_DISPLAY_REQUIRED = 0x00000002
            ctypes.windll.kernel32.SetThreadExecutionState(
                ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
            )
        except:
            pass
    elif IS_MAC:
        try:
            # caffeinate prevents Mac from sleeping (runs in background)
            subprocess.Popen(
                ["caffeinate", "-u", "-t", str(INTERVAL_SECONDS + 5)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except:
            pass


def reset_system_state():
    """Reset system state on exit."""
    if IS_WINDOWS:
        try:
            import ctypes
            ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)
        except:
            pass


def stealth_activity():
    """Simulate activity without visible disruption - perfect for movie watching!"""
    
    if IS_MAC:
        prevent_system_idle()
        return

    # Method 1: Tiny invisible mouse wiggle (1 pixel - unnoticeable)
    try:
        x, y = pyautogui.position()
        pyautogui.moveTo(x + 1, y, duration=0)
        pyautogui.moveTo(x, y, duration=0)
    except pyautogui.FailSafeException:
        # Mouse is in a corner - skip mouse movement, use other methods
        pass
    
    # Method 2: Press a harmless key
    try:
        # F15 doesn't exist on most keyboards - does nothing visible
        pyautogui.press('f15')
    except:
        try:
            # Fallback: Shift key (invisible effect)
            pyautogui.press('shift')
        except:
            pass
    
    # Method 3: Prevent system idle (OS-specific)
    prevent_system_idle()


# Get OS name for display
os_name = "Windows" if IS_WINDOWS else "macOS" if IS_MAC else "Linux"

print("=" * 50)
print("🎬 Stay Active - Stealth Mode")
print("=" * 50)
print(f"💻 Platform: {os_name}")
print(f"⏱️  Interval: every {INTERVAL_SECONDS} seconds")
print("👀 No visible mouse movement - enjoy your movie!")
print("🛑 Stop: Press Ctrl+C")
print("=" * 50)
print()

try:
    while True:
        stealth_activity()
        print(f"[{time.strftime('%H:%M:%S')}] 🟢 Staying active (stealth)")
        time.sleep(INTERVAL_SECONDS)

except KeyboardInterrupt:
    reset_system_state()
    print("\n" + "=" * 50)
    print("👋 Stay Active stopped. Enjoy your break!")
    print("=" * 50)
