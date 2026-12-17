"""
Hold-to-Talk Voice Chat App
Hold button to speak, release to translate

Port: 5001
URL: http://localhost:5001/realtime
"""

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room, leave_room
from googletrans import Translator
from gtts import gTTS
import base64
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'realtime-voice-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet', max_http_buffer_size=100e6)

# Initialize services
translator = Translator()

# Store active voice rooms
voice_rooms = {}
active_voice_users = {}

@app.route('/')
def index():
    return render_template('realtime_voice.html')

@app.route('/realtime')
def realtime_voice():
    return render_template('realtime_voice.html')

@socketio.on('connect')
def handle_connect():
    print(f'Client connected: {request.sid}')

@socketio.on('disconnect')
def handle_disconnect():
    if request.sid in active_voice_users:
        user_info = active_voice_users[request.sid]
        room_id = user_info.get('room_id', 'global_voice')
        
        emit('user_left_voice', {
            'username': user_info['username']
        }, room=room_id, broadcast=True)
        
        if room_id in voice_rooms and request.sid in voice_rooms[room_id]:
            voice_rooms[room_id].remove(request.sid)
        
        del active_voice_users[request.sid]
        print(f'{user_info["username"]} disconnected')

@socketio.on('join_voice_room')
def handle_join_voice(data):
    room_id = data.get('room_id', 'global_voice')
    username = data.get('username', 'Anonymous')
    speak_lang = data.get('speak_lang', 'en')
    hear_lang = data.get('hear_lang', 'en')
    
    active_voice_users[request.sid] = {
        'username': username,
        'speak_lang': speak_lang,
        'hear_lang': hear_lang,
        'room_id': room_id
    }
    
    join_room(room_id)
    
    if room_id not in voice_rooms:
        voice_rooms[room_id] = []
    voice_rooms[room_id].append(request.sid)
    
    emit('user_joined_voice', {
        'username': username,
        'speak_lang': speak_lang,
        'hear_lang': hear_lang,
        'user_count': len(voice_rooms[room_id]),
        'timestamp': datetime.now().strftime('%H:%M:%S')
    }, room=room_id, broadcast=True, include_self=False)
    
    emit('room_info', {
        'room_id': room_id,
        'user_count': len(voice_rooms[room_id])
    })
    
    print(f'{username} joined voice room: {room_id}')

@socketio.on('voice_chunk')
def handle_voice_chunk(data):
    if request.sid not in active_voice_users:
        return
    
    user_info = active_voice_users[request.sid]
    room_id = user_info['room_id']
    
    try:
        audio_data = data.get('audio')
        is_final = data.get('is_final', False)
        
        emit('receive_voice_chunk', {
            'username': user_info['username'],
            'audio': audio_data,
            'speak_lang': user_info['speak_lang'],
            'is_final': is_final,
            'timestamp': datetime.now().strftime('%H:%M:%S.%f')[:-3]
        }, room=room_id, broadcast=True, include_self=False)
        
    except Exception as e:
        print(f"Error handling voice chunk: {e}")

@socketio.on('realtime_translation')
def handle_realtime_translation(data):
    if request.sid not in active_voice_users:
        return
    
    user_info = active_voice_users[request.sid]
    room_id = user_info['room_id']
    
    try:
        original_text = data.get('text', '')
        source_lang = user_info['speak_lang']
        target_lang = user_info['hear_lang']
        
        if not original_text.strip():
            return
        
        print(f'Translating: "{original_text}" from {source_lang} to {target_lang}')
        
        # Translate
        translated = translator.translate(original_text, src=source_lang, dest=target_lang)
        translated_text = translated.text
        
        print(f'Translation: "{translated_text}"')
        
        # Generate audio
        tts = gTTS(text=translated_text, lang=target_lang, slow=False)
        audio_file = f'temp_voice_{request.sid}.mp3'
        tts.save(audio_file)
        
        with open(audio_file, 'rb') as audio:
            audio_data = base64.b64encode(audio.read()).decode('utf-8')
        
        os.remove(audio_file)
        
        # Broadcast translation
        emit('realtime_translation_result', {
            'username': user_info['username'],
            'original_text': original_text,
            'translated_text': translated_text,
            'audio_data': audio_data,
            'source_lang': source_lang,
            'target_lang': target_lang,
            'timestamp': datetime.now().strftime('%H:%M:%S')
        }, room=room_id, broadcast=True)
        
    except Exception as e:
        print(f"Translation error: {e}")
        emit('translation_error', {'error': str(e)})

@socketio.on('interim_text')
def handle_interim_text(data):
    if request.sid not in active_voice_users:
        return
    
    user_info = active_voice_users[request.sid]
    room_id = user_info['room_id']
    
    emit('interim_text_update', {
        'username': user_info['username'],
        'text': data.get('text', ''),
        'timestamp': datetime.now().strftime('%H:%M:%S.%f')[:-3]
    }, room=room_id, broadcast=True, include_self=False)

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🎤 HOLD-TO-TALK VOICE CHAT APP")
    print("=" * 60)
    print("📍 Server: http://localhost:5001/realtime")
    print("💬 Features:")
    print("   - Hold button to speak")
    print("   - Real-time transcription")
    print("   - Instant translation")
    print("   - Long speech support")
    print("=" * 60)
    print("🚀 Server starting...\n")
    socketio.run(app, debug=True, host='0.0.0.0', port=5001, allow_unsafe_werkzeug=True)
