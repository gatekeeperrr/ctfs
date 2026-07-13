import struct

with open("valid_ticket.bin", "wb") as f:
    f.write(struct.pack("<II", 0xC0FFEE, 10))
    f.write(b"HELLOWORLD")
