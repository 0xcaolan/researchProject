from gtts import gTTS
import os

def generate_english_accent_pinyin(pinyin_text, filename="student_attempt.wav"):
    """
    Uses an English TTS engine to read Pinyin, 
    simulating a learner with a heavy English accent.
    """
    # We tell gTTS the language is English ('en') 
    # but give it Mandarin Pinyin text
    tts = gTTS(text=pinyin_text, lang='en')
    tts.save(filename)
    print(f"🤖 Generated English-accented audio: {filename}")
