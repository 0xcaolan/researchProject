import numpy as np
from fastdtw import fastdtw
from scipy.spatial.distance import euclidean
from scipy.stats import pearsonr

def normalize_pitch(pitch_series):
    """
    Converts absolute Hz to relative semitones (Z-score normalization).
    This allows us to compare 'shapes' regardless of the speaker's voice pitch.
    """
    # 1. Remove zeros/NaNs for calculation (silence has no pitch)
    valid_pitch = pitch_series[pitch_series > 0]
    
    if len(valid_pitch) == 0:
        return np.zeros_like(pitch_series)
    
    # 2. Calculate statistics
    mean_f0 = np.mean(valid_pitch)
    std_f0 = np.std(valid_pitch)
    
    # Avoid division by zero if the pitch is perfectly flat
    if std_f0 == 0: 
        std_f0 = 1.0

    # 3. Apply Z-score formula: (x - mean) / std
    # This centers the pitch at 0 and scales it by variance.
    normalized = (pitch_series - mean_f0) / std_f0
    
    # Silence (0 in input) should remain "silence" (e.g., -5 sigma) or be masked.
    # For now, we'll just mask the zeros back in.
    normalized[pitch_series == 0] = 0
    
    return normalized

def calculate_tone_score(user_pitch, target_pitch):
    # 1. Voice Activity Check (VAD)
    user_voiced_frames = np.count_nonzero(user_pitch)
    # Fixed typo here: 'taret' -> 'target'
    target_voiced_frames = np.count_nonzero(target_pitch)

    if user_voiced_frames < (target_voiced_frames * 0.3):
        print("⚠️ No speech detected (or attempt too short)")
        return 0.0, [], user_pitch, target_pitch

    # 2. Normalize both signals
    user_norm = normalize_pitch(np.array(user_pitch))
    target_norm = normalize_pitch(np.array(target_pitch))

    # 3. Dynamic Time Warping (DTW)
    # We flatten to ensure 1D, and use lambda to avoid the SciPy shape error
    u_input = user_norm.flatten()
    t_input = target_norm.flatten()
    
    # Absolute difference is the standard 'distance' for 1D pitch
    dist, path = fastdtw(u_input, t_input, dist=lambda x, y: np.abs(x - y))

    # 4. Calculate Similarity Score
    avg_dist = dist / len(path)
    # Heuristic: 1.5 is the distance threshold where score becomes 0
    raw_score = 100 * (1 - (avg_dist / 0.8))
    final_score = max(0, min(100, raw_score))
    
    return final_score, path, user_norm, target_norm# --- TEST BLOCK ---
if __name__ == "__main__":
    # Simulate a "Teacher" saying Tone 4 (Falling)
    # Starts high (250Hz), goes low (150Hz)
    teacher = np.linspace(250, 150, 50) 
    
    # Simulate a "Student" saying Tone 4 but SLOWER and LOWER PITCHED
    # Starts high (180Hz), goes low (100Hz), takes 80 frames (slower)
    student = np.linspace(180, 100, 80)
    
    score, path, u_norm, t_norm = calculate_tone_score(student, teacher)
    
    print(f"DTW Distance calculated.")
    print(f"Alignment Path Length: {len(path)}")
    print(f"Final Score: {score:.2f}/100")
    
    # Check normalization:
    print(f"\nDebug stats:")
    print(f"Teacher Mean: {np.mean(teacher):.2f} Hz -> Norm Mean: {np.mean(t_norm):.2f}")
    print(f"Student Mean: {np.mean(student):.2f} Hz -> Norm Mean: {np.mean(u_norm):.2f}")
