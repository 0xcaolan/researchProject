import numpy as np
from core.visualizer import plot_tone_comparison
from core.generator import generate_reference_audio
from core.recorder import record_audio
from core.fake_student import generate_english_accent_pinyin # <--- 1. New Import
from dsp.features import extract_pitch_contour
from dsp.scoring import calculate_tone_score

# SET THIS TO TRUE TO TEST WITH THE ENGLISH ACCENT BOT
# SET THIS TO FALSE TO USE YOUR ACTUAL MICROPHONE
USE_TEST_MODE = True 

def run_lesson(word_to_practice, pinyin_for_test="Nee How"):
    print(f"--- Lesson: {word_to_practice} ---")
    
    # 1. Teacher
    teacher_file = "teacher_ref.wav"
    generate_reference_audio(word_to_practice, filename=teacher_file)
    t_times, t_pitch = extract_pitch_contour(teacher_file)
    
    # 2. Student (Decision Logic)
    student_file = "student_attempt.wav"
    
    if USE_TEST_MODE:
        print(f"\n🤖 TEST MODE: Generating English-accented Pinyin for '{pinyin_for_test}'")
        generate_english_accent_pinyin(pinyin_for_test, filename=student_file)
    else:
        print("\n🎤 PRACTICE MODE: Get ready to speak...")
        record_audio(student_file, duration=3) 
    
    # 3. Analyze
    s_times, s_pitch = extract_pitch_contour(student_file)
    
    # 4. Score
    score, _, _, _ = calculate_tone_score(s_pitch, t_pitch)
    print(f"\n🏆 Final Tone Accuracy: {score:.2f}%")

    # 5. Visual Feedback 
    print("\nGenerating feedback graph...")
    plot_tone_comparison(t_times, t_pitch, s_times, s_pitch, score)

if __name__ == "__main__":
    # You can pass phonetic English to guide the TTS
    run_lesson("你好", pinyin_for_test="Nee How")
