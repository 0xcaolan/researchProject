import matplotlib.pyplot as plt
import numpy as np


import matplotlib.pyplot as plt
import numpy as np

def plot_tone_comparison(t_times, t_pitch, s_times, s_pitch, score):
    """
    Plots the Teacher's pitch vs. the Student's pitch.
    """
    plt.figure(figsize=(10, 6))
    
    # Plot Teacher (The Goal)
    plt.plot(t_times, t_pitch, label='Teacher (Reference)', color='green', linewidth=2)
    
    # Plot Student (The Attempt)
    plt.plot(s_times, s_pitch, label='Student (You)', color='blue', linestyle='--', linewidth=2)
    
    plt.title(f"Tone Comparison (Score: {score:.2f}%)")
    plt.xlabel("Time (s)")
    plt.ylabel("Pitch (Hz)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Save to file instead of blocking the terminal
    output_file = "tone_comparison.png"
    plt.savefig(output_file)
    print(f"📊 Graph saved to {output_file}")
    plt.close()
