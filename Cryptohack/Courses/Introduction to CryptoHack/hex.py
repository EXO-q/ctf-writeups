HEX: str = "63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d"

from itertools import batched

# Custom conversion
print("* Individual ASCII conversion:")
for h1, h2 in batched(HEX, 2):
    hex_byte: str = h1 + h2
    ascii_code: int = int(hex_byte, base=16)
    print(f"{hex_byte} -> {chr(ascii_code)}")

# Built-in functions conversion
string_data: bytes = bytes.fromhex(HEX)
flag: str = string_data.decode()
print("Flag:", flag)
