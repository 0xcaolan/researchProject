import librosa
import numpy as np

def extract_pitch_contour(audio_path):
    # 1. Load audio
    y, sr = librosa.load(audio_path, sr=16000)

    # 2. TRIM SILENCE (New Step) ✂️
    # top_db=20: Anything 20dB quieter than your loudest moment is cut.
    # This removes the delay at the start and the click at the end.
    y_trimmed, _ = librosa.effects.trim(y, top_db=20)

    # 3. Extract Pitch (f0) from the TRIMMED audio
    f0, voiced_flag, voiced_probs = librosa.pyin(
        y_trimmed, 
        fmin=librosa.note_to_hz('C2'), 
        fmax=librosa.note_to_hz('C7')
    )

    # 4. CLEANING: Mask unvoiced parts
    # We use numpy's nan_to_num just in case pyin returned NaNs
    f0 = np.nan_to_num(f0)
    f0[~voiced_flag] = 0 

    # 5. Create the time-stamps for the new trimmed length
    times = librosa.times_like(f0)

    return times, f0
