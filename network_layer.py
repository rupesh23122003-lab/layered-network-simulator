def add_header(data, src, dest):
    return f"{src}->{dest}:{data}"

def remove_header(packet):
    header, data = packet.split(":")
    src, dest = header.split("->")
    return src, dest, data