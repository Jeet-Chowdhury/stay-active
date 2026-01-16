import pyautogui
import time
import random

# Fail-safe: move mouse to top-left corner to stop script instantly
pyautogui.FAILSAFE = True

# Shorter interval is more reliable for keeping Teams active
INTERVAL_SECONDS = 30  # every 30 seconds

print("Stay Active started! Press Ctrl+C to stop.")
print(f"Moving mouse every {INTERVAL_SECONDS} seconds...")

try:
    while True:
        x, y = pyautogui.position()

        # Use a larger, randomized movement (Teams may ignore tiny movements)
        offset = random.randint(5, 20)
        
        # Move mouse in a small pattern and back
        pyautogui.moveTo(x + offset, y, duration=0.1)
        pyautogui.moveTo(x, y + offset, duration=0.1)
        pyautogui.moveTo(x, y, duration=0.1)
        
        # Press Shift key (does nothing visible but registers as activity)
        pyautogui.press('shift')
        
        print(f"[{time.strftime('%H:%M:%S')}] Activity simulated ✓")
        
        time.sleep(INTERVAL_SECONDS)

except KeyboardInterrupt:
    print("\nStay Active stopped.")
