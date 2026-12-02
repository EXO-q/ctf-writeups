HEX: str = "0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104"

from pwn import xor

raw_bits: bytes = bytes.fromhex(HEX)

# Flag known format is "crypto{...}"
key_start: bytes = xor(raw_bits[:7], b"crypto{") # First 7 bytes
key_last: bytes = xor(raw_bits[-1:], b'}') # Last byte
key: bytes = key_start + key_last

result: bytes = xor(raw_bits, key)
flag: str = result.decode()

print("Key:", key.decode())
print("Flag:", flag)
