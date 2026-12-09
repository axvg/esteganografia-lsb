import subprocess
import sys
import tempfile
from pathlib import Path

import lsb_image

USAGE = """python lsb_video.py hide clip.mp4 "secret text" output.mkv
python lsb_video.py read output.mkv"""

FRAME_NAME = "%05d.png"


def run_ffmpeg(*arguments):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *arguments], check=True)


def split_frames(video_path, folder):
    run_ffmpeg("-i", video_path, "-pix_fmt", "rgb24", str(folder / FRAME_NAME))
    return sorted(folder.glob("*.png"))


def join_frames(folder, output_path):
    # FFV1 keeps every pixel
    run_ffmpeg("-i", str(folder / FRAME_NAME), "-c:v", "ffv1", "-pix_fmt", "bgr0", output_path)


def hide(input_path, text, output_path):
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        first_frame = str(split_frames(input_path, folder)[0])
        changed = lsb_image.hide(first_frame, text, first_frame)
        join_frames(folder, output_path)
    return changed


def read(video_path):
    with tempfile.TemporaryDirectory() as temp:
        first_frame = split_frames(video_path, Path(temp))[0]
        return lsb_image.read(str(first_frame))


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "hide":
        changed = hide(sys.argv[2], sys.argv[3], sys.argv[4])
        print(f"Done. {changed} values changed in the first frame.")
    elif len(sys.argv) == 3 and sys.argv[1] == "read":
        print(read(sys.argv[2]))
    else:
        print(USAGE)
