import librosa
import numpy as np
import scipy.signal

def get_syllable_intervals(audio_path, expected_syllables=None, min_silence_duration=0.1):
    """
    Splits audio into syllable chunks using Energy Envelopes.
    
    Args:
        audio_path (str): Path to .wav file.
        expected_syllables (int): Optional hint to tune sensitivity.
        
    Returns:
        intervals (list): List of tuples [(start_time, end_time), ...]
        envelope (np.array): The energy curve (for visualization).
        times (np.array): Time axis for the envelope.
    """
    y, sr = librosa.load(audio_path, sr=16000)
    
    # 1. Calculate Energy (RMS)
    # frame_length=2048 (~128ms) is good for catching syllable cores
    hop_length = 512
    rmse = librosa.feature.rms(y=y, frame_length=2048, hop_length=hop_length)[0]
    
    # 2. Smooth the Envelope (remove jitter)
    # This helps avoid double-counting a single syllable
    rmse = scipy.ndimage.gaussian_filter1d(rmse, sigma=2)
    
    # 3. Normalize (0 to 1)
    rmse = (rmse - np.min(rmse)) / (np.max(rmse) - np.min(rmse))
    
    # 4. Find Peaks (Syllable Nuclei)
    # height=0.1: Must be at least 10% of max volume
    # distance=10: Peaks must be ~300ms apart (avoids splitting one syllable)
    peaks, _ = scipy.signal.find_peaks(rmse, height=0.1, distance=10)
    
    # 5. Find Boundaries (Valleys)
    # We define a boundary as the minimum energy point between two peaks
    intervals = []
    times = librosa.times_like(rmse, sr=sr, hop_length=hop_length)
    
    # If no peaks found, return whole file
    if len(peaks) == 0:
        return [(0, times[-1])], rmse, times

    # Start of first syllable (roughly) - find where energy first crosses 10%
    # This is a simple heuristic; a "valley finding" loop is more robust for middle segments
    boundaries = [0] 
    
    for i in range(len(peaks) - 1):
        # Look for the lowest point between current peak and next peak
        p1 = peaks[i]
        p2 = peaks[i+1]
        valley_idx = p1 + np.argmin(rmse[p1:p2])
        boundaries.append(times[valley_idx])
    
    boundaries.append(times[-1]) # End of file
    
    # Convert boundaries to interval tuples
    for i in range(len(boundaries) - 1):
        intervals.append((boundaries[i], boundaries[i+1]))

    return intervals, rmse, times
