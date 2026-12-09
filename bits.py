LENGTH_BITS = 32


def set_bit(value, bit):
    return value - value % 2 + bit


def read_bit(value):
    return value % 2


def number_to_bits(number, size):
    return [(number >> position) & 1 for position in range(size - 1, -1, -1)]


def bits_to_number(bits):
    number = 0
    for bit in bits:
        number = number * 2 + bit
    return number


def text_to_bits(text):
    data = text.encode("utf-8")
    # message length goes first
    bits = number_to_bits(len(data), LENGTH_BITS)
    for byte in data:
        bits += number_to_bits(byte, 8)
    return bits


def bits_to_text(bits):
    byte_count = bits_to_number(bits[:LENGTH_BITS])
    end = LENGTH_BITS + byte_count * 8
    if end > len(bits):
        raise ValueError("No hidden message found.")
    data = bytearray()
    for start in range(LENGTH_BITS, end, 8):
        data.append(bits_to_number(bits[start:start + 8]))
    return data.decode("utf-8")


def hide_in_values(values, text):
    bits = text_to_bits(text)
    if len(bits) > len(values):
        raise ValueError(f"Message needs {len(bits)} values, got {len(values)}.")
    changed = 0
    for index, bit in enumerate(bits):
        new_value = set_bit(values[index], bit)
        if new_value != values[index]:
            changed += 1
        values[index] = new_value
    return changed


def read_from_values(values):
    byte_count = bits_to_number([read_bit(value) for value in values[:LENGTH_BITS]])
    needed = LENGTH_BITS + byte_count * 8
    return bits_to_text([read_bit(value) for value in values[:needed]])
