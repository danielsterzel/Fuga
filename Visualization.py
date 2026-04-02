import matplotlib.pyplot as plt
import numpy as np
from DataModel.AudioData import AudioData


def to_db(spectrogram):
    return 20 * np.log10(spectrogram / np.max(spectrogram) + 1e-10)


def plot_spectrogram(spectrogram, label=None):

    spectrogram = to_db(spectrogram)
    plt.figure(figsize=(10, 8))
    plt.title(f"{label} Audio spectrogram")
    plt.imshow(spectrogram.T, origin="lower", aspect="auto", vmin=-80, vmax=0)
    plt.xlabel("Time frames")
    plt.ylabel("Frequency values")
    plt.colorbar()
    plt.show()


def plot_spectrogram_range(spectrogram_dict):

    for label, spectrograms in spectrogram_dict.items():
        for spectrogram in spectrograms:
            plot_spectrogram(spectrogram, label)
