INT_CODE: int = 11515195063862318899931685488813747395775516287289682636499965282714637259206269

from itertools import batched
from Crypto.Util.number import long_to_bytes

def decimal_to_hex(code: int) -> str:
    # Removing '0x' prefix
    hex_string: str = hex(code)[2:]
    return hex_string

def hex_to_unicode(hex_string: str) -> str:
    message: str = ''
    for h1, h2 in batched(hex_string, 2):
        hex_byte: str = h1 + h2
        ascii_code: int = int(hex_byte, base=16)
        message += chr(ascii_code)
    return message

# Custom conversion
hex_string: str = decimal_to_hex(INT_CODE)
flag: str = hex_to_unicode(hex_string)
print("Flag:", flag)

# PyCryptodome library conversion
raw_bits: bytes = long_to_bytes(INT_CODE)
flag: str = raw_bits.decode()
print("Flag:", flag)
