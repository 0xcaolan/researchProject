import whisper
import pypinyin
import parselmouth
import numpy as np
import textgrid
import os

# --- MODULE 1: THE EAR (ASR) ---
class ASRWrapper:
    def __init__(self, model_size="base"):
        print(f"Loading Whisper model: {model_size}...")
        self.model = whisper.load_model(model_size)

    def transcribe(self, audio_path):
        """
        Returns the text and rough segment timestamps.
        """
        result = self.model.transcribe(audio_path)
        return {
            "text": result["text"],
            "segments": result["segments"] # Contains start/end times for phrases
        }

# --- MODULE 2: THE LINGUIST (G2P) ---
class LinguistWrapper:
    def __init__(self):
        pass

    def get_pinyin(self, text):
        """
        Converts text to a list of (initial, final, tone).
        Input: "你好"
        Output: [['n', 'i', '3'], ['h', 'ao', '3']]
        """
        # strict=False allows getting initials and finals separately
        pinyin_list = pypinyin.pinyin(
            text, 
            style=pypinyin.Style.TONE3, 
            neutral_tone_with_five=True
        )
        
        # NOTE: This is a simplified split. A robust version needs complex regex 
        # because pypinyin outputs "ni3". We are keeping it "dumb" for now.
        return pinyin_list

# --- MODULE 3: THE PHYSICIST (PITCH) ---
class PitchWrapper:
    def __init__(self):
        pass

    def extract_pitch(self, audio_path):
        """
        Returns timestamps (X-axis) and pitch in Hz (Y-axis).
        """
        sound = parselmouth.Sound(audio_path)
        
        # The arguments: time_step=None (auto), min_pitch=75, max_pitch=600 (standard for speech)
        pitch = sound.to_pitch(time_step=None, pitch_floor=75.0, pitch_ceiling=600.0)
        
        # Convert to numpy arrays for easy math later
        pitch_values = pitch.selected_array['frequency']
        timestamps = pitch.xs()
        
        # Filter out 0s (unvoiced silence) to make graphs cleaner
        # We replace 0 with NaN so they don't plot as a drop to bottom
        pitch_values[pitch_values == 0] = np.nan
        
        return timestamps, pitch_values

# --- MODULE 4: THE JUDGE (ALIGNMENT PARSER) ---
class AlignmentParser:
    """
    Phase 1: Uses Whisper's timestamps (Rough).
    Phase 2: You will swap this to read MFA TextGrids.
    """
    def parse_mfa_textgrid(self, textgrid_path):
        """
        Parses a standard TextGrid file output by MFA.
        """
        tg = textgrid.TextGrid.fromFile(textgrid_path)
        phone_tier = tg[1] # Usually tier 1 is phones, tier 0 is words
        
        alignment_data = []
        for interval in phone_tier:
            if interval.mark: # Ignore empty silences
                alignment_data.append({
                    "phone": interval.mark,
                    "start": interval.minTime,
                    "end": interval.maxTime
                })
        return alignment_data
