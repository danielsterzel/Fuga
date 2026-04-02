from enum import StrEnum, auto

class AudioLabel(StrEnum):
    FUGA_CLEAN = "fuga_clean"
    DOUBLE_CLAP_CLEAN = "clap_clean"
    FUGA_NOISE = "fuga_noise"
    DOUBLE_CLAP_NOISE = "clap_noise"
    SILENCE = "silence"
    OFFICE_BACKGROUND = "office_background"
    CAFE_BACKGROUND = "cafe_background"
    UNKNOWN = auto()

