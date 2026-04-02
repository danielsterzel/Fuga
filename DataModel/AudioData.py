from dataclasses import dataclass

from DataModel.AudioLabel import AudioLabel
import numpy as np

@dataclass
class AudioData:
    path: str
    label: AudioLabel
    data: np.ndarray
    sample_rate: int = 48_000


