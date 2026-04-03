import numpy as np
import matplotlib.pyplot as plt
import os

# 1. AUTO-CREATE RESULTS FOLDER
# This ensures the "results" folder exists on your Desktop
if not os.path.exists('results'):
    os.makedirs('results')

# 2. PARAMETERS (Physics Constants)
fs = 1000              # Sampling frequency (Hz)
t = np.arange(0, 1, 1/fs)
f_tx = 50              # Transmitted signal frequency (Hz)

# Doppler shift math
v = 7500               # Satellite velocity in LEO (m/s)
c = 3e8                # Speed of light (m/s)
f_doppler = f_tx * (v / c)

# 3. SIGNAL GENERATION
# Transmitted signal (Pure Sine Wave)
tx_signal = np.cos(2 * np.pi * f_tx * t)

# Received signal (Frequency shifted by Doppler)
rx_signal = np.cos(2 * np.pi * (f_tx + f_doppler) * t)

# Simple Compensation (Ideal case)
comp_signal = np.cos(2 * np.pi * (f_tx) * t)

# 4. PLOT RESULTS
plt.figure(figsize=(12, 6))
plt.plot(t[:200], tx_signal[:200], label="Transmitted (Base)", color='blue', linewidth=2)
plt.plot(t[:200], rx_signal[:200], label="Received (Doppler Shifted)", color='red', linestyle='--')
plt.plot(t[:200], comp_signal[:200], label="Compensated", color='green', alpha=0.5)

plt.title(f"Doppler Effect Simulation: Satellite Velocity = {v} m/s", fontsize=14)
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend(loc='upper right')
plt.grid(True, linestyle=':', alpha=0.7)

# 5. SAVE AND SHOW
# This saves the image into your results folder
output_path = "results/output_plot.png"
plt.savefig(output_path)
print(f"--- SUCCESS ---")
print(f"File saved as: {output_path}")
plt.show()