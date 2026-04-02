import os

import sounddevice as sd
import numpy as np
import re
import save as sv

DATA_FOLDER_PATH = "./data"

SAMPLING_RATE = 48_000
CHANNELS = 1
RECORDING_DURATION = 4


class Recorder:
    def __init__(
        self,
        sampling_rate=SAMPLING_RATE,
        channels=CHANNELS,
        duration=RECORDING_DURATION,
    ):

        self.sampling_rate = sampling_rate
        self.channels = channels
        self.recording_duration = duration

    def __fill_defaults(self):
        sd.default.channels = self.channels
        sd.default.samplerate = self.sampling_rate

    def record_and_return(self, play=False) -> np.ndarray:

        self.__fill_defaults()

        print(f"Recording started ... recording duration: [{self.recording_duration}]")
        audio = sd.rec(int(self.recording_duration * self.sampling_rate))
        sd.wait()

        if play:
            print("Playing audio ...")
            sd.play(audio)
            sd.wait()
        return audio

    @staticmethod
    def __save_audio(audio_array: np.ndarray, data_path: str):

        idx = sv.return_index(data_path)
        np.save(f"{data_path}/audio_{idx}.npy", audio_array)

    @staticmethod
    def __natural_key(filename):
        return [
            int(text) if text.isdigit() else text.lower()
            for text in re.split(r"(\d+)", filename)
        ]

    def play_specific_audio(self, num):
        for file in sorted(os.listdir(DATA_FOLDER_PATH), key=self.__natural_key):

            if re.search(rf"({num})", file):
                filepath = os.path.join(DATA_FOLDER_PATH, file)
                audio = np.load(filepath)
                sd.play(audio, self.sampling_rate)
                sd.wait()
                return

    def start_record_loop(self):

        ctr = 0
        while True:
            ctr += 1
            print(f"\n[{ctr}]Recording ...\n")
            audio = self.record_and_return()
            self.__save_audio(audio, DATA_FOLDER_PATH)
