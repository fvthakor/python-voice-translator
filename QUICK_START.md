# 🚀 Quick Start Guide

## ✨ Each App is Now in Its Own Folder!

```
📁 01-original-chat/      → Text chat (Port 5000)
📁 02-hold-to-talk/       → Hold button voice (Port 5001)
📁 03-auto-voice-chat/    → Auto voice - Just talk! (Port 5002) ⭐
```

---

## 🎯 How to Run Any App

### Simple 3 Steps:

```bash
# 1. Go to app folder
cd 01-original-chat
# OR
cd 02-hold-to-talk
# OR
cd 03-auto-voice-chat

# 2. Run the app
python app.py

# 3. Open browser!
```

**That's it!** ✅

---

## 📱 App URLs

| App | Folder | Command | URL |
|-----|--------|---------|-----|
| **Original Chat** | `01-original-chat/` | `python app.py` | http://localhost:5000 |
| **Hold-to-Talk** | `02-hold-to-talk/` | `python app.py` | http://localhost:5001/realtime |
| **Auto Voice** ⭐ | `03-auto-voice-chat/` | `python app.py` | http://localhost:5002/auto |
| **Audio Test** 🔊 | `03-auto-voice-chat/` | `python app.py` | http://localhost:5002/test |

---

## 🔊 Recommended: Test Audio First!

```bash
# 1. Go to auto voice folder
cd 03-auto-voice-chat

# 2. Run server
python app.py

# 3. Test audio
# Open: http://localhost:5002/test

# 4. Then use chat
# Open: http://localhost:5002/auto
```

---

## 📦 First Time Setup

```bash
# Install dependencies (only once)
pip install -r requirements.txt

# Then run any app!
cd 03-auto-voice-chat
python app.py
```

---

## 🎉 What's New?

### ✅ Better Organization!

**Before:** All files mixed together  
**Now:** Each app in separate folder!

**Before:**
```
server.py
realtime_server.py
auto_voice_server.py
templates/
  chat.html
  realtime_voice.html
  auto_voice.html
```

**Now:**
```
01-original-chat/
  app.py
  templates/chat.html
  
02-hold-to-talk/
  app.py
  templates/realtime_voice.html
  
03-auto-voice-chat/
  app.py
  templates/auto_voice.html
  templates/audio_test.html
```

**Much cleaner!** 🎯

---

## 💡 Benefits

### ✅ Each App is Independent
- Can copy folder anywhere
- Share specific app easily
- No file conflicts

### ✅ Easy to Find
- Clear folder names
- Numbered in order
- Each has own README

### ✅ Simple to Run
- Just `cd` and `python app.py`
- All files in one place
- No confusion!

---

## 🎨 Choose Your App

### Use **01-original-chat** if:
- ✅ You want text chat
- ✅ You need chat history
- ✅ You prefer typing

### Use **02-hold-to-talk** if:
- ✅ You want walkie-talkie style
- ✅ You like holding buttons
- ✅ You want control

### Use **03-auto-voice-chat** if: ⭐
- ✅ You want easiest experience
- ✅ You don't want to hold buttons
- ✅ You want natural phone call
- ✅ **RECOMMENDED!**

---

## 🚀 Ready to Start?

```bash
# Recommended: Start with Auto Voice!
cd 03-auto-voice-chat
python app.py

# Test audio: http://localhost:5002/test
# Then chat: http://localhost:5002/auto
```

---

**Enjoy your organized voice translation apps!** 📁✨🎉
