# 🎤 Hold-to-Talk Voice Chat

## What is this?

Hold a button to speak, release to translate. Like a walkie-talkie with instant translation!

---

## 🚀 How to Run

### 1. Install Dependencies
```bash
cd 02-hold-to-talk
pip install flask flask-socketio googletrans==4.0.0rc1 gtts eventlet
```

### 2. Start Server
```bash
python app.py
```

### 3. Open in Browser
```
http://localhost:5001/realtime
```

---

## ✨ Features

- ✅ **Hold button to speak** - like a walkie-talkie
- ✅ Real-time voice transcription
- ✅ Instant translation when you release
- ✅ Audio playback of translation
- ✅ Perfect for long speeches
- ✅ Multi-user voice rooms

---

## 🎯 How to Use

1. **Enter your name**
2. **Select "I Speak" language** (e.g., Hindi)
3. **Select "Convert To" language** (e.g., English)
4. **Click "Start Voice Chat"**
5. **Hold the big microphone button** 🎤
6. **Speak while holding**
7. **Release when done**
8. **Translation appears + plays audio!** 🔊

---

## 🌐 Supported Languages

- English, Hindi, Spanish, French, German
- Chinese, Japanese, Korean, Arabic
- Russian, Portuguese, Italian
- And many more!

---

## 📊 Best For

✅ Controlled voice input  
✅ Long speeches or explanations  
✅ When you want to review before sending  
✅ Walkie-talkie style communication  

---

## 🔧 Technical Details

- **Port:** 5001
- **Server:** Flask + Flask-SocketIO
- **Translation:** googletrans (FREE)
- **Text-to-Speech:** gTTS (FREE)
- **Real-time:** WebSocket (Socket.IO)

---

## 💡 Tips

- **Hold** the button firmly while speaking
- Speak clearly and at normal pace
- **Release** when you finish your thought
- Wait for translation before speaking again
- Use Chrome or Edge for best results

---

## 🎨 Interface

- **Large circular mic button** - Easy to hold
- **Live transcription** - See your words as you speak
- **Translation display** - See translated text
- **Audio playback** - Hear translation automatically
- **Activity log** - Track all conversations

---

**Enjoy controlled voice translation!** 🎤
