import librosa
import numpy as np

def extract_features(audio_path):
    # 1. Load: Raw signal (y) and sample rate (sr)
    y, sr = librosa.load(audio_path, sr=16000)
    
    # 2. Transform: Convert to Mel Spectrogram
    # n_mfft: window size; hop_length: stride between windows
    mel_spec = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=80)
    
    # 3. Log Scale: Humans perceive loudness logarithmically (decibels)
    log_mel_spec = librosa.power_to_db(mel_spec)
    
    return log_mel_spec # Shape: (80, time_steps)
