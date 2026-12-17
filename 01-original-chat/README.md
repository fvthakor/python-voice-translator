# 📱 Original Chat App

## What is this?

Traditional text chat with optional voice input. Click to speak, click to send. Full chat history saved.

---

## 🚀 How to Run

### 1. Install Dependencies
```bash
cd 01-original-chat
pip install flask flask-socketio googletrans==4.0.0rc1 eventlet
```

### 2. Start Server
```bash
python app.py
```

### 3. Open in Browser
```
http://localhost:5000
```

---

## ✨ Features

- ✅ Text messaging
- ✅ Voice input option (click mic button)
- ✅ Full chat history
- ✅ Multi-user support
- ✅ Real-time translation
- ✅ Typing indicators

---

## 🎯 How to Use

1. **Enter your name**
2. **Select "I Speak" language** (e.g., Hindi)
3. **Select "Hear In" language** (e.g., English)
4. **Click "Join Chat"**
5. **Type message** OR **Click voice button** to speak
6. **Click Send** 📤

---

## 🌐 Supported Languages

- English, Hindi, Spanish, French, German
- Chinese, Japanese, Korean, Arabic
- Russian, Portuguese, Italian
- And many more!

---

## 📊 Best For

✅ Text conversations  
✅ Group discussions  
✅ Reviewing message history  
✅ Mixed text/voice input  

---

## 🔧 Technical Details

- **Port:** 5000
- **Server:** Flask + Flask-SocketIO
- **Translation:** googletrans (FREE)
- **Real-time:** WebSocket (Socket.IO)

---

## 💡 Tips

- Open multiple browser tabs to test multi-user chat
- All messages are translated automatically
- Use voice for quick messages
- Type for longer, detailed messages

---

**Enjoy chatting with translation!** 💬
