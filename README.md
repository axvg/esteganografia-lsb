# LSB steganography

Hide a text message in an image, an audio file or a video.

The program changes only the last bit of each number, so the file looks and sounds the same.

```
84 = 01010100   bit 1 ->   85 = 01010101
```

## Files

| File | What it does |
|---|---|
| `bits.py` | Turns text into bits and writes or reads the last bit. |
| `lsb_image.py` | Hides text in the pixels of an image. |
| `lsb_audio.py` | Hides text in the samples of a WAV file. |
| `lsb_video.py` | Hides text in the first frame of a video. |
| `test.py` | Checks that we can read the hidden text again. |

## How to use it

You need Python 3, Pillow (`pip install pillow`) and ffmpeg for video.

```
python lsb_image.py hide photo.png "Hola UNI" output.png
python lsb_image.py read output.png

python lsb_audio.py hide voice.wav "Hola UNI" output.wav
python lsb_audio.py read output.wav

python lsb_video.py hide clip.mp4 "Hola UNI" output.mkv
python lsb_video.py read output.mkv

python test.py
```

## Message format

The first 32 bits store the length of the text in bytes. Then comes the text in UTF-8.

## Limits

- It does not encrypt the message.
- JPEG, MP3 and H.264 destroy the message. Use PNG, WAV and FFV1.
- It is easy to detect with statistics.
