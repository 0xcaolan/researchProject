import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np

def record_audio(filename="student_attempt.wav", duration=3, fs=16000):
    """
    Records audio from the default microphone.
    
    Args:
        filename (str): Output path.
        duration (int): Seconds to record.
        fs (int): Sample rate (16000 is standard for speech).
    """
    print(f"🎤 Recording for {duration} seconds... GO!")
    
    # 1. Record raw data (blocking until done)
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    
    print("✅ Recording complete.")
    
    # 2. Save to WAV file
    # We multiply by 32767 to convert float (-1.0 to 1.0) to 16-bit PCM for WAV
    wav.write(filename, fs, (recording * 32767).astype(np.int16))
