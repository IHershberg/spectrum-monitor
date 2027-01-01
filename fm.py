import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import decimate
from scipy.io import wavfile

# Constants
SAMPLE_RATE = 250000
AUDIO_RATE = SAMPLE_RATE // 8

# Takes the sample from the iq file
samples = np.fromfile("fm.iq", dtype=np.complex64)
print("Total samples:", len(samples), "\nTotal time:", len(samples)/SAMPLE_RATE)
print(samples[:3])

# Uses the fast Fourier transform to get the strength of each frequency
strengths = np.fft.fftshift(np.abs(np.fft.fft(samples)))

# Gets the matching list of frequencies corresponding to strengths
frequencies = np.fft.fftshift(np.fft.fftfreq(len(samples), 1/SAMPLE_RATE))

# Graphs the spectrum using the strengths and frequencies
plt.figure()
plt.plot(frequencies, strengths)
plt.title("IQ Signal Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Strength")
plt.savefig("fm_spectrum.png")

# Finds the change in frequency using FM demodulation to determine sound
sound = np.angle(samples[1:] * np.conj(samples[:-1]))
print(len(sound))

# Creates playable audio from the sound list by aligning it with the audio rate
audio = decimate(sound, 8)

# Scales the audio so it will play (its value fall between -1 and 1)
audio = audio / np.max(np.abs(audio))

# Creates the audio file
wavfile.write("fm.wav", AUDIO_RATE, audio)

