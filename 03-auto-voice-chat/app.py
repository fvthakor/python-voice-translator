"""
🎤 AUTO-CONTINUOUS VOICE TRANSLATION SERVER
Automatic voice recognition - just talk naturally like a phone call!
No button holding needed - voice recognition runs continuously

Port: 5002
URL: http://localhost:5002/auto
"""

from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
from googletrans import Translator
from gtts import gTTS
import os
import base64
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'auto-voice-translation-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# Initialize translator
translator = Translator()

# Store active users
active_users = {}

# Supported languages
LANGUAGES = {
    'en': 'English',
    'hi': 'Hindi',
    'es': 'Spanish',
    'fr': 'French',
    'de': 'German',
    'zh-CN': 'Chinese',
    'ja': 'Japanese',
    'ko': 'Korean',
    'ar': 'Arabic',
    'ru': 'Russian',
    'pt': 'Portuguese',
    'it': 'Italian'
}

@app.route('/')
def index():
    return render_template('auto_voice_simple.html')

@app.route('/auto')
def auto():
    return render_template('auto_voice_simple.html')

@app.route('/simple')
def simple():
    return render_template('auto_voice_simple.html')

@app.route('/test')
def audio_test():
    return render_template('audio_test.html')

@app.route('/live-test')
def live_test():
    return render_template('live_test.html')

@socketio.on('connect')
def handle_connect():
    print(f'✅ Client connected: {request.sid}')
    emit('connection_response', {'status': 'connected', 'sid': request.sid})

@socketio.on('disconnect')
def handle_disconnect():
    if request.sid in active_users:
        username = active_users[request.sid]['username']
        del active_users[request.sid]
        print(f'❌ User disconnected: {username}')
        emit('user_left', {'username': username}, broadcast=True)

@socketio.on('join_auto_chat')
def handle_join(data):
    """Handle user joining the auto voice chat"""
    username = data.get('username', 'Anonymous')
    speak_lang = data.get('speak_lang', 'en')
    convert_lang = data.get('convert_lang', 'hi')
    
    active_users[request.sid] = {
        'username': username,
        'speak_lang': speak_lang,
        'convert_lang': convert_lang
    }
    
    print(f'👤 {username} joined - Speaking: {LANGUAGES.get(speak_lang)}, Converting to: {LANGUAGES.get(convert_lang)}')
    
    emit('joined_auto_chat', {
        'username': username,
        'speak_lang': speak_lang,
        'convert_lang': convert_lang,
        'message': f'{username} joined the auto voice chat'
    }, broadcast=True)

@socketio.on('auto_voice_text')
def handle_auto_voice_text(data):
    """
    Handle incoming text from automatic continuous voice recognition
    Now supports REAL-TIME interim translation too!
    """
    if request.sid not in active_users:
        emit('error', {'message': 'User not in chat'})
        return
    
    user_info = active_users[request.sid]
    username = user_info['username']
    original_text = data.get('text', '')
    is_final = data.get('is_final', False)  # True when speech segment ends
    is_interim = data.get('is_interim', False)  # True for real-time interim results
    speak_lang = user_info['speak_lang']
    convert_lang = user_info['convert_lang']
    
    if not original_text.strip():
        return
    
    # Log based on type
    if is_interim:
        print(f'🎤 {username} (INTERIM): "{original_text}"')
    else:
        print(f'🎤 {username} (FINAL): "{original_text}"')
    
    # Broadcast original text immediately (for both interim and final)
    emit('auto_original_text', {
        'username': username,
        'text': original_text,
        'lang': speak_lang,
        'is_final': is_final,
        'is_interim': is_interim,
        'timestamp': datetime.now().strftime('%H:%M:%S')
    }, broadcast=True)
    
    # TRANSLATE EVERYTHING - both interim and final!
    # NEW: Send to EACH user in THEIR preferred language!
    if original_text.strip():
        try:
            # Get all other users and their language preferences
            print(f'📋 Active users: {len(active_users)} total')
            for other_sid, other_user_info in active_users.items():
                print(f'   - {other_user_info["username"]} (SID: {other_sid[:8]}...)')
            
            for other_sid, other_user_info in active_users.items():
                # Skip sending to yourself
                if other_sid == request.sid:
                    print(f'⏭️ Skipping self (SID: {request.sid[:8]}...)')
                    continue
                
                print(f'🎯 Processing for user: {other_user_info["username"]} (SID: {other_sid[:8]}...)')
                
                # Translate to what THEY want to hear
                target_lang = other_user_info['convert_lang']
                
                try:
                    # Translate: your speak_lang → their convert_lang
                    print(f'   Translating: {speak_lang} → {target_lang}')
                    translated = translator.translate(original_text, src=speak_lang, dest=target_lang)
                    translated_text = translated.text
                    
                    if is_interim:
                        print(f'⚡ REAL-TIME Translation for {other_user_info["username"]}: "{translated_text}" ({speak_lang}→{target_lang})')
                    else:
                        print(f'🌍 FINAL Translation for {other_user_info["username"]}: "{translated_text}" ({speak_lang}→{target_lang})')
                    
                    # Send translation to this specific user using 'to' parameter
                    print(f'   Sending translation to SID: {other_sid[:8]}...')
                    socketio.emit('auto_translated_text', {
                        'username': username,
                        'original_text': original_text,
                        'translated_text': translated_text,
                        'original_lang': speak_lang,
                        'translated_lang': target_lang,
                        'is_interim': is_interim,
                        'timestamp': datetime.now().strftime('%H:%M:%S')
                    }, to=other_sid)
                    
                    # Generate audio for this specific user in THEIR language
                    try:
                        print(f'   Generating audio in {target_lang}...')
                        tts = gTTS(text=translated_text, lang=target_lang, slow=False)
                        audio_file = f'temp_audio_{other_sid}_{datetime.now().timestamp()}.mp3'
                        tts.save(audio_file)
                        
                        # Read audio file and convert to base64
                        with open(audio_file, 'rb') as audio:
                            audio_data = base64.b64encode(audio.read()).decode('utf-8')
                        
                        # Clean up
                        os.remove(audio_file)
                        
                        print(f'   Sending audio to SID: {other_sid[:8]}... (size: {len(audio_data)} bytes)')
                        # Send audio to this specific user ONLY using socketio.emit with 'to'
                        socketio.emit('auto_translated_audio', {
                            'username': username,
                            'audio_data': audio_data,
                            'text': translated_text,
                            'lang': target_lang,
                            'is_interim': is_interim
                        }, to=other_sid)
                        
                        if is_interim:
                            print(f'⚡ REAL-TIME Audio sent to {other_user_info["username"]}: "{translated_text}"')
                        else:
                            print(f'🔊 FINAL Audio sent to {other_user_info["username"]}: "{translated_text}"')
                        
                    except Exception as e:
                        print(f'❌ Audio generation error for {other_user_info["username"]}: {e}')
                        import traceback
                        traceback.print_exc()
                        
                except Exception as e:
                    print(f'❌ Translation error for {other_user_info["username"]}: {e}')
                    import traceback
                    traceback.print_exc()
                
        except Exception as e:
            print(f'❌ General translation error: {e}')
            import traceback
            traceback.print_exc()
            if is_final:
                emit('error', {'message': f'Translation failed: {str(e)}'})

@socketio.on('auto_interim_text')
def handle_auto_interim_text(data):
    """
    Handle interim (in-progress) text from automatic continuous recognition
    Shows what user is saying in real-time before they finish speaking
    """
    if request.sid not in active_users:
        return
    
    user_info = active_users[request.sid]
    username = user_info['username']
    interim_text = data.get('text', '')
    
    if interim_text.strip():
        # Broadcast interim text to show typing indicator
        emit('auto_interim_update', {
            'username': username,
            'text': interim_text,
            'timestamp': datetime.now().strftime('%H:%M:%S')
        }, broadcast=True)

@socketio.on('typing_status')
def handle_typing_status(data):
    """Handle typing/speaking status"""
    if request.sid not in active_users:
        return
    
    user_info = active_users[request.sid]
    username = user_info['username']
    is_speaking = data.get('is_speaking', False)
    
    emit('user_typing_status', {
        'username': username,
        'is_speaking': is_speaking
    }, broadcast=True, include_self=False)

@socketio.on('generate_test_audio')
def handle_generate_test_audio(data):
    """Generate test audio for audio testing page"""
    text = data.get('text', 'This is a test')
    lang = data.get('lang', 'en')
    
    try:
        print(f'🎤 Generating test audio: "{text}" in {lang}')
        
        # Generate audio
        tts = gTTS(text=text, lang=lang, slow=False)
        audio_file = f'temp_test_audio_{request.sid}.mp3'
        tts.save(audio_file)
        
        # Read and encode
        with open(audio_file, 'rb') as audio:
            audio_data = base64.b64encode(audio.read()).decode('utf-8')
        
        # Clean up
        os.remove(audio_file)
        
        # Send audio
        emit('test_audio_response', {
            'audio_data': audio_data,
            'text': text,
            'lang': lang
        })
        
        print(f'✅ Test audio generated successfully')
        
    except Exception as e:
        print(f'❌ Test audio generation error: {e}')
        emit('error', {'message': f'Failed to generate audio: {str(e)}'})

@socketio.on('translate_with_audio')
def handle_translate_with_audio(data):
    """Translate text and generate audio for testing"""
    text = data.get('text', '')
    source_lang = data.get('source_lang', 'en')
    target_lang = data.get('target_lang', 'hi')
    
    try:
        print(f'🌍 Translating: "{text}" from {source_lang} to {target_lang}')
        
        # Translate
        translated = translator.translate(text, src=source_lang, dest=target_lang)
        translated_text = translated.text
        
        print(f'✅ Translation: "{translated_text}"')
        
        # Generate audio
        tts = gTTS(text=translated_text, lang=target_lang, slow=False)
        audio_file = f'temp_translation_audio_{request.sid}.mp3'
        tts.save(audio_file)
        
        # Read and encode
        with open(audio_file, 'rb') as audio:
            audio_data = base64.b64encode(audio.read()).decode('utf-8')
        
        # Clean up
        os.remove(audio_file)
        
        # Send response
        emit('translation_audio_response', {
            'original_text': text,
            'translated_text': translated_text,
            'audio_data': audio_data,
            'source_lang': source_lang,
            'target_lang': target_lang
        })
        
        print(f'✅ Translation audio sent successfully')
        
    except Exception as e:
        print(f'❌ Translation error: {e}')
        emit('error', {'message': f'Translation failed: {str(e)}'})

@socketio.on('test_voice_translation')
def handle_test_voice_translation(data):
    """Handle live voice translation test - speak and hear translation only"""
    text = data.get('text', '')
    source_lang = data.get('source_lang', 'en')
    target_lang = data.get('target_lang', 'hi')
    
    try:
        print(f'🎤 Live Test - Input: "{text}" ({source_lang} → {target_lang})')
        
        # Translate the spoken text
        translated = translator.translate(text, src=source_lang, dest=target_lang)
        translated_text = translated.text
        
        print(f'🌍 Live Test - Translation: "{translated_text}"')
        
        # Generate audio for the translation
        tts = gTTS(text=translated_text, lang=target_lang, slow=False)
        audio_file = f'temp_live_test_{request.sid}.mp3'
        tts.save(audio_file)
        
        # Read and encode audio
        with open(audio_file, 'rb') as audio:
            audio_data = base64.b64encode(audio.read()).decode('utf-8')
        
        # Clean up temp file
        os.remove(audio_file)
        
        # Send back only the translation audio
        emit('test_translation_audio', {
            'translated_text': translated_text,
            'audio_data': audio_data,
            'source_lang': source_lang,
            'target_lang': target_lang
        })
        
        print(f'🔊 Live Test - Audio sent for: "{translated_text}"')
        
    except Exception as e:
        print(f'❌ Live Test Error: {e}')
        emit('error', {'message': f'Live test failed: {str(e)}'})

if __name__ == '__main__':
    print('\n' + '='*60)
    print('🎤 AUTO-CONTINUOUS VOICE TRANSLATION SERVER')
    print('='*60)
    print('📍 Server URL: http://localhost:5002')
    print('🌐 Auto Voice Chat: http://localhost:5002/auto')
    print('🔊 Audio Tests: http://localhost:5002/test')
    print('🎙️ Live Voice Test: http://localhost:5002/live-test')
    print('='*60)
    print('✨ Features:')
    print('   - Automatic continuous voice recognition')
    print('   - No button holding needed')
    print('   - Just talk naturally like a phone call')
    print('   - Real-time transcription & translation')
    print('   - Auto-restart recognition')
    print('   - Live voice testing')
    print('='*60)
    print('🚀 Server starting...\n')
    
    socketio.run(app, host='0.0.0.0', port=5002, debug=True)
