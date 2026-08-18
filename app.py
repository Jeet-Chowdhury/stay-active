import pyautogui
import time
import random
import platform
import subprocess
import os

# Fail-safe: move mouse to top-left corner to stop script instantly
pyautogui.FAILSAFE = True

# Interval between activity simulations
INTERVAL_SECONDS = 30  # every 30 seconds

# Detect operating system
IS_WINDOWS = platform.system() == "Windows"
IS_MAC = platform.system() == "Darwin"
IS_LINUX = platform.system() == "Linux"

# Single persistent caffeinate process for Mac
caffeinate_proc = None
accessibility_warning_shown = False

# Harmless keep-alive key.
# NOTE: do NOT use F13/F14/F15 on macOS - on Apple keyboards those are mapped to
# system media keys (F14 = brightness down, F15 = brightness up), so pressing
# them repeatedly ramps the display brightness up. 'shift' alone is a no-op.
STEALTH_KEY = "shift" if IS_MAC else "f15"


def prevent_system_idle():
    """Prevent system from going idle - works on Windows, Mac, and Linux."""
    global caffeinate_proc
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
        # Start persistent caffeinate if not already running
        if caffeinate_proc is None:
            try:
                # -d prevents display sleep, -i prevents idle sleep
                # -w waits for this python process to exit
                caffeinate_proc = subprocess.Popen(
                    ["caffeinate", "-d", "-i", "-w", str(os.getpid())],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            except:
                pass


def reset_system_state():
    """Reset system state on exit."""
    global caffeinate_proc
    if IS_WINDOWS:
        try:
            import ctypes
            ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)
        except:
            pass
    elif IS_MAC:
        if caffeinate_proc:
            try:
                caffeinate_proc.terminate()
                caffeinate_proc.wait(timeout=1)
            except:
                pass
            caffeinate_proc = None


def stealth_activity():
    """Simulate activity without visible disruption - perfect for movie watching!"""
    global accessibility_warning_shown

    # Method 1: Tiny invisible mouse wiggle (1 pixel - unnoticeable)
    try:
        x, y = pyautogui.position()
        pyautogui.moveTo(x + 1, y, duration=0)
        pyautogui.moveTo(x, y, duration=0)
    except pyautogui.FailSafeException:
        # Mouse is in a corner - skip mouse movement, use other methods
        pass
    except Exception as e:
        if IS_MAC and not accessibility_warning_shown:
            print("\n⚠️ Note: PyAutoGUI mouse simulation failed. If the mouse does not move,")
            print("   please check 'Accessibility' permissions for your Terminal/Python app")
            print("   in System Settings -> Privacy & Security -> Accessibility.\n")
            accessibility_warning_shown = True
    
    # Method 2: Press a harmless key (see STEALTH_KEY note above)
    try:
        pyautogui.press(STEALTH_KEY)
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
