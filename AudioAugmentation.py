import numpy as np


def mel(freq):
    return 2595 * np.log10(1 + (freq / 700))


def mel_spectrogram(audio_wave: np.ndarray):

    spectrogram = []

    audio_wave = audio_wave.reshape(-1)
    window_size = 512
    hop_size = 128

    for i in range(0, len(audio_wave) - window_size, hop_size):
        window = audio_wave[i : i + window_size]
        window = window * np.hanning(window_size)

        fft = np.fft.fft(window)

        magnitude = np.abs(fft[: window_size // 2])

        mel_magnitude = np.log1p(magnitude)
        spectrogram.append(mel_magnitude)

    return np.array(spectrogram)


def mel_spectrogram_range(audio_container):
    spectrograms = {}
    for audio in audio_container:
        spectrogram = mel_spectrogram(audio.data)
        if audio.label not in spectrograms:
            spectrograms[audio.label] = []

        spectrograms[audio.label].append(spectrogram)
    return spectrograms
