import numpy as np
import matplotlib.pyplot as plt

# Constants
SAMPLE_RATE = 100
FREQUENCY = 5
FULL_WAVE = 2 * np.pi

# Calculates the moment of each measurement using the sample rate
times = np.arange(SAMPLE_RATE) * (1/SAMPLE_RATE)
print(times)

# Generates a signal at specified times with a specified frequency
signal = np.sin(FULL_WAVE * times * FREQUENCY)

# Creates a graph containing the signal at specified time measurements 
plt.plot(times, signal, "o-")
plt.savefig("signal.png")
