HEX: str = "73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d"

from pwn import xor

raw_bits: bytes = bytes.fromhex(HEX)

first_char: bytes = b'c'
xor_key: bytes = xor(raw_bits[:1], first_char)
result: bytes = xor(raw_bits, xor_key)

flag: str = result.decode()
print(f"Flag:", flag)
