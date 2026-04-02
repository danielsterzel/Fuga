from Recorder import Recorder
import Visualization as v
import AudioAugmentation as aa
from DataModel.AudioDataContainer import AudioDataContainer
import random

DATA_FOLDER_PATH = "./data"

recorder = Recorder()

container = AudioDataContainer()
container.fill_along_with_labels(DATA_FOLDER_PATH)

indices = random.sample(range(len(container)), 20)
samples = [container[i] for i in indices]
spectrograms = aa.mel_spectrogram_range(samples)
v.plot_spectrogram_range(spectrograms)
