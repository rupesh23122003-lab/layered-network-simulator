def checksum(data):
    return sum(bytearray(data.encode())) % 256

def add_frame(data):
    cs = checksum(data)
    return f"{data}|{cs}"

def check_frame(frame):
    data, cs = frame.split('|')
    return checksum(data) == int(cs)