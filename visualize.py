import numpy as np
import matplotlib.pyplot as plt
from scoring import calculate_tone_score

# 1. Define the input data 📝
# Teacher: 50 frames of a falling Tone 4 (250Hz to 150Hz)
teacher = np.linspace(250, 150, 50) 

# Student: 80 frames of a falling Tone 4 (180Hz to 100Hz) - Slower and lower pitch
student = np.linspace(180, 100, 80)

# 2. Run the scoring logic 🧮
# This returns the score, the alignment path, and the normalized versions of the pitch
score, path, u_norm, t_norm = calculate_tone_score(student, teacher)

# 3. Visualization Logic 📉
def plot_dtw_path(path, save_path="dtw_path.png"):
    # Unpack the path tuples into two separate lists for plotting
    student_indices = [p[0] for p in path] 
    teacher_indices = [p[1] for p in path]

    plt.figure(figsize=(8, 8))
    
    # Plot the actual alignment path found by DTW
    plt.plot(student_indices, teacher_indices, 'b-', linewidth=2, label="Warp Path")
    
    # Plot a diagonal line to show what "perfectly synced" speed would look like
    plt.plot([0, max(student_indices)], [0, max(teacher_indices)], 'r--', alpha=0.5, label="Perfect Sync")

    plt.title(f"DTW Alignment (Score: {score:.2f}/100)")
    plt.xlabel("Student Frame Index (Time)")
    plt.ylabel("Teacher Frame Index (Time)")
    plt.legend()
    plt.grid(True)
    
    plt.savefig(save_path)
    print(f"Plot saved to {save_path}")

# Run the plot
plot_dtw_path(path)
