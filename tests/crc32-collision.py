import zlib

in1 = b"Hundemarke"
in2 = b"92294"

crc1 = zlib.crc32(in1)
crc2 = zlib.crc32(in2)
print(crc1 == crc2)
