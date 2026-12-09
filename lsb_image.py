import sys

from PIL import Image

from bits import hide_in_values, read_from_values

USAGE = """python lsb_image.py hide photo.png "secret text" output.png
python lsb_image.py read output.png"""


def color_values(image):
    values = []
    for red, green, blue in image.getdata():
        values.extend([red, green, blue])
    return values


def hide(input_path, text, output_path):
    image = Image.open(input_path).convert("RGB")
    values = color_values(image)
    changed = hide_in_values(values, text)
    pixels = [tuple(values[i:i + 3]) for i in range(0, len(values), 3)]
    image.putdata(pixels)
    # JPEG would destroy the message
    image.save(output_path, "PNG")
    return changed


def read(path):
    image = Image.open(path).convert("RGB")
    return read_from_values(color_values(image))


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "hide":
        changed = hide(sys.argv[2], sys.argv[3], sys.argv[4])
        print(f"Done. {changed} values changed by 1.")
    elif len(sys.argv) == 3 and sys.argv[1] == "read":
        print(read(sys.argv[2]))
    else:
        print(USAGE)
