import numpy as np
import matplotlib.pyplot as plt

# Constants
SAMPLE_RATE = 100
FIVE_HZ = 5
TWENTY_HZ = 20
FULL_WAVE = 2 * np.pi
HEIGHT_RATIO = 3

# Calculates the moment of each measurement using the sample rate
times = np.arange(SAMPLE_RATE) * (1/SAMPLE_RATE)

# Creates waves for each frequency
five_hz_wave = np.sin(FULL_WAVE * times * FIVE_HZ)
twenty_hz_wave = np.sin(FULL_WAVE * times * TWENTY_HZ) * HEIGHT_RATIO

# Generates a signal by combining multiple waves
signal = five_hz_wave + twenty_hz_wave

# Creates a graph containing the signal at specified time measurements 
plt.plot(times, signal, "o-")
plt.title("5 Hz + 20 Hz Combined Signal")
plt.xlabel("Time (Seconds)")
plt.ylabel("Amplitude")
plt.savefig("signal.png")

# Uses the fast Fourier transform to get the strength of each frequency
strengths = np.abs(np.fft.rfft(signal))

# Gets the matching list of frequencies corresponding to strengths
frequencies = np.fft.rfftfreq(len(signal), 1/SAMPLE_RATE)

# Graphs the spectrum using the strengths and frequencies
plt.figure()
plt.plot(frequencies, strengths)
plt.title("5 Hz + 20 Hz Combined Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Strength")
plt.savefig("spectrum.png")