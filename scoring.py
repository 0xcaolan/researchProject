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
    """
    Aligns two pitch contours using DTW and calculates a similarity score.
    Returns: score (0-100), detailed_path
    """
    # 1. Normalize both signals
    user_norm = normalize_pitch(np.array(user_pitch))
    target_norm = normalize_pitch(np.array(target_pitch))

    # 2. Dynamic Time Warping (DTW)
    # dist: total distance between the curves
    # path: list of tuples [(user_idx, target_idx), ...]
    dist, path = fastdtw(user_norm, target_norm)

    # 3. Calculate Similarity Score
    # Lower distance = Higher score.
    # We need to map the distance to a 0-100 scale.
    # A distance of 0 is a perfect match. 
    # A distance of len(path) * 2 is a very bad match (arbitrary heuristic).
    
    max_error = len(path) * 2.0  # Tolerance threshold
    raw_score = 100 * (1 - (dist / max_error))
    
    # Clamp score between 0 and 100
    final_score = max(0, min(100, raw_score))
    
    return final_score, path, user_norm, target_norm

# --- TEST BLOCK ---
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
