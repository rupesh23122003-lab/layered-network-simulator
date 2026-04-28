def encode(data):
    return ''.join(format(ord(i), '08b') for i in data)

def decode(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)