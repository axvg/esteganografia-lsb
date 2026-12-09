import math
import subprocess
import tempfile
import wave
from array import array
from pathlib import Path

from PIL import Image

import lsb_audio
import lsb_image
import lsb_video
from bits import bits_to_text, set_bit, text_to_bits

MESSAGE = "Reunión a las 15:00 en la UNI"
SAMPLE_RATE = 44100


def test_bits():
    assert set_bit(84, 1) == 85
    assert set_bit(85, 0) == 84
    assert set_bit(-1803, 0) == -1804
    assert bits_to_text(text_to_bits(MESSAGE)) == MESSAGE


def survives_jpeg(png_path, folder):
    jpeg_path = folder / "secret.jpg"
    Image.open(png_path).save(jpeg_path, quality=95)
    try:
        return lsb_image.read(str(jpeg_path)) == MESSAGE
    except (ValueError, UnicodeDecodeError):
        return False


def test_image(folder):
    original = folder / "photo.png"
    secret = folder / "secret.png"
    Image.new("RGB", (64, 64), (120, 80, 200)).save(original)
    lsb_image.hide(str(original), MESSAGE, str(secret))
    assert lsb_image.read(str(secret)) == MESSAGE
    assert not survives_jpeg(secret, folder)


def write_tone(path):
    samples = array("h", (int(12000 * math.sin(2 * math.pi * 440 * n / SAMPLE_RATE))
                          for n in range(SAMPLE_RATE)))
    with wave.open(str(path), "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(SAMPLE_RATE)
        file.writeframes(samples.tobytes())


def test_audio(folder):
    original = folder / "tone.wav"
    secret = folder / "secret.wav"
    write_tone(original)
    lsb_audio.hide(str(original), MESSAGE, str(secret))
    assert lsb_audio.read(str(secret)) == MESSAGE


def test_video(folder):
    original = folder / "clip.mkv"
    secret = folder / "secret.mkv"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
                    "-i", "testsrc=duration=1:size=160x120:rate=5", str(original)], check=True)
    lsb_video.hide(str(original), MESSAGE, str(secret))
    assert lsb_video.read(str(secret)) == MESSAGE


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        test_bits()
        print("bits: ok")
        test_image(folder)
        print("image: ok")
        test_audio(folder)
        print("audio: ok")
        test_video(folder)
        print("video: ok")
