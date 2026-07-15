# 🎬 Stay Active - Stealth Mode

A lightweight, cross-platform Python utility that keeps your computer active and prevents apps like Microsoft Teams, Slack, or Zoom from showing you as "Away" - even while watching movies in full screen!

## ✨ Features

- 🎬 **Stealth Mode** – Works invisibly, no distracting mouse movements
- 🖥️ **Full Screen Compatible** – Works while watching movies, videos, presentations
- 💻 **Cross-Platform** – Supports Windows, macOS, and Linux
- 🖱️ **Invisible Activity** – 1-pixel mouse wiggle (unnoticeable)
- ⌨️ **Silent Keyboard** – Uses F15 key (does nothing visible)
- 🔋 **Prevents Sleep** – Keeps display and system awake
- ⏱️ **Configurable Interval** – Default 30 seconds, easily adjustable
- 🛡️ **Fail-safe** – Move mouse to top-left corner to instantly stop

## 🚀 Installation

### Prerequisites
- Python 3.7+

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/Jeet-Chowdhury/stay-active.git
   cd stay-active
   ```

2. Create and activate virtual environment (recommended):
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 📖 Usage

### Run the script
```bash
python app.py
```

### Output
```
==================================================
🎬 Stay Active - Stealth Mode
==================================================
💻 Platform: Windows
⏱️  Interval: every 30 seconds
👀 No visible mouse movement - enjoy your movie!
🛑 Stop: Press Ctrl+C
==================================================

[18:01:06] 🟢 Staying active (stealth)
[18:01:36] 🟢 Staying active (stealth)
...
```

### Stop the script
- Press `Ctrl+C` in the terminal, or
- Move your mouse to the **top-left corner** of the screen (fail-safe)

## 💻 Platform Support

| Platform | Method Used |
|----------|-------------|
| 🪟 Windows | `SetThreadExecutionState` API |
| 🍎 macOS | `caffeinate` command + Mouse wiggle + Keyboard simulation |
| 🐧 Linux | Mouse wiggle + keyboard simulation |

## ⚙️ Configuration

Edit `app.py` to change the interval:

```python
INTERVAL_SECONDS = 30  # Change to desired seconds
```

## 📦 Build Standalone Executable

### Windows
```bash
pip install pyinstaller
pyinstaller --onefile app.py
```

### macOS/Linux
```bash
pip install pyinstaller
pyinstaller --onefile app.py
```

The executable will be in the `dist/` folder.

## 🎬 Use Cases

- 📺 Watching movies/videos while appearing "Available" on Teams
- 🎮 Gaming sessions without going "Away"
- 📖 Reading documents without mouse interaction
- ☕ Taking breaks while staying green

## ❓ FAQ

**Q: Will it work with full screen videos?**  
A: Yes! The script runs at the system level and works regardless of what app is in focus.

**Q: Will it affect my movie playback?**  
A: No! The mouse movement is just 1 pixel (invisible) and key presses use non-existent keys.

**Q: Does it work with Teams, Slack, Zoom?**  
A: Yes, it works with any app that tracks user activity.

## 🛡️ Disclaimer

This tool is intended for legitimate use cases like preventing screen timeout during presentations or keeping status active during work hours. Use responsibly and in accordance with your organization's policies.

## 📄 License

MIT License - feel free to use and modify!

---

Made with ❤️ to stay green on Teams while enjoying movies 🟢🎬
