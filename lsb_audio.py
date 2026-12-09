import sys
import wave
from array import array

from bits import hide_in_values, read_from_values

USAGE = """python lsb_audio.py hide voice.wav "secret text" output.wav
python lsb_audio.py read output.wav"""

SIGNED_16_BIT = "h"


def open_wav(path):
    with wave.open(path, "rb") as file:
        if file.getsampwidth() != 2:
            raise ValueError("Only 16-bit WAV files work.")
        params = file.getparams()
        samples = array(SIGNED_16_BIT, file.readframes(file.getnframes()))
    return samples, params


def hide(input_path, text, output_path):
    samples, params = open_wav(input_path)
    changed = hide_in_values(samples, text)
    with wave.open(output_path, "wb") as output:
        output.setparams(params)
        output.writeframes(samples.tobytes())
    return changed


def read(path):
    samples, _ = open_wav(path)
    return read_from_values(samples)


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "hide":
        changed = hide(sys.argv[2], sys.argv[3], sys.argv[4])
        print(f"Done. {changed} samples changed by 1.")
    elif len(sys.argv) == 3 and sys.argv[1] == "read":
        print(read(sys.argv[2]))
    else:
        print(USAGE)
