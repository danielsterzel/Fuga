from DataModel.AudioData import AudioData
from DataModel.AudioLabel import AudioLabel
import numpy as np
import os

class AudioDataContainer:

    def __init__(self):
        self._data = []
    def __len__(self):
        return len(self._data)
    def __getitem__(self, idx):
        return self._data[idx]
    def __iter__(self):
        return iter(self._data)

    def fill_along_with_labels(self, data_folder):

        labels = os.listdir(data_folder)

        for path, dirname, files in os.walk(data_folder):

            for file in files:
                fpath = str(os.path.join(path, file))
                label = os.path.dirname(fpath).split('/').pop()

                if label == "data":
                    audio_l = AudioLabel.UNKNOWN
                else: audio_l = AudioLabel(label)

                audio_f = np.load(fpath)
                audio = AudioData(path=fpath, label=audio_l, data=audio_f)

                self._data.append(audio)
    def view_data(self):
        for audio in self._data:
            print(f"AUDIO FILE: {audio.path}\nAUDIO LABEL: {audio.label}\n")

