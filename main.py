import numpy as np
from core.generator import generate_reference_audio
from core.recorder import record_audio
from core.fake_student import generate_english_accent_pinyin
from dsp.features import extract_pitch_contour
from dsp.segmentation import get_syllable_intervals # <--- Import fixed
from dsp.scoring import grade_lesson # <--- Using the new function
from core.visualizer import plot_tone_comparison

USE_TEST_MODE = True

def run_lesson(word_to_practice, pinyin_for_test="Nee How"):
    print(f"--- Lesson: {word_to_practice} ---")
    
    # 1. Setup Teacher (The "Golden Record")
    teacher_file = "teacher_ref.wav"
    generate_reference_audio(word_to_practice, filename=teacher_file)
    t_times, t_pitch = extract_pitch_contour(teacher_file)
    t_intervals, _, _ = get_syllable_intervals(teacher_file) #
    
    # 2. Get Student Input
    student_file = "student_attempt.wav"
    if USE_TEST_MODE:
        print(f"🤖 Test Mode: '{pinyin_for_test}'")
        generate_english_accent_pinyin(pinyin_for_test, filename=student_file)
    else:
        print("🎤 Speak now...")
        record_audio(student_file, duration=4)
        
    # 3. Process Student
    s_times, s_pitch = extract_pitch_contour(student_file)
    s_intervals, _, _ = get_syllable_intervals(student_file)
    
    # 4. Grading (The new Production Logic)
    final_score, breakdown = grade_lesson(
        s_pitch, t_pitch, 
        s_intervals, t_intervals, 
        s_times, t_times
    )
    
    # 5. Report Card
    print(f"\n🏆 Final Score: {final_score:.1f}%")
    if breakdown:
        print("📊 Breakdown:")
        for i, score in enumerate(breakdown):
            status = "✅" if score > 80 else "❌"
            print(f"   Syllable {i+1}: {score:.1f}% {status}")

    # 6. Visualization
    # (Pass the breakdown scores to the visualizer in the future)
    plot_tone_comparison(t_times, t_pitch, s_times, s_pitch, final_score)

if __name__ == "__main__":
    # Test with the longer sentence to verify the loop
    run_lesson("你好不客气", pinyin_for_test="Nee How Boo Kuh Chee")
