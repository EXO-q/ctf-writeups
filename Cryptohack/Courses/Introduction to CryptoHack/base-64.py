HEX: str = "72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf"

from string import ascii_uppercase, ascii_lowercase, digits
from itertools import batched
import base64

def hex_to_bin(hex_string: str) -> str:
    encoded: str = ''
    for h1, h2 in batched(hex_string, 2):
        hex_byte: str = h1 + h2
        ascii_code: int = int(hex_byte, base=16)
        encoded += format(ascii_code, '08b')
    return encoded

def bin_to_base64(bin_string: str) -> str:
    BASE64_CHARSET: str = ascii_uppercase + ascii_lowercase + digits + '+/'

    encoded: str = ''
    for i in range(0, len(bin_string), 6):
        bits_chunk: str = bin_string[i: (i + 6)]
        code: int = int(bits_chunk, base=2)
        encoded += BASE64_CHARSET[code]
    return encoded

# Custom conversion
bits: str = hex_to_bin(HEX)
flag: str = bin_to_base64(bits)
print("Flag:", flag)

# Base64 library conversion
raw_bits: bytes = bytes.fromhex(HEX)
base64_encoded: bytes = base64.b64encode(raw_bits)
flag: str = base64_encoded.decode()
print("Flag:", flag)
