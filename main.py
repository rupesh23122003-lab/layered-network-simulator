from physical_layer import encode, decode
from data_link_layer import add_frame, check_frame
from network_layer import add_header, remove_header

def sender(message):
    print("Original Message:", message)

    # Network Layer
    packet = add_header(message, "A", "B")

    # Data Link Layer
    frame = add_frame(packet)

    # Physical Layer
    signal = encode(frame)

    return signal

def receiver(signal):
    # Physical Layer
    frame = decode(signal)

    # Data Link Layer
    if not check_frame(frame):
        print("Error detected!")
        return

    data = frame.split('|')[0]

    # Network Layer
    src, dest, message = remove_header(data)

    print("\nReceived Message:", message)
    print("From:", src, "To:", dest)

# Run simulation
signal = sender("Hello Rupesh")
receiver(signal)