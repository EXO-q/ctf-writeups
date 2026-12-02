LABEL: str = "label"
XOR_KEY: int = 13

import pwn

raw_bits: bytes = bytes(LABEL, 'utf-8')

# Manual XOR operation
xor_result: bytes = bytes(
  b ^ XOR_KEY for b in raw_bits
)
flag: str = xor_result.decode()
print(f"Flag: crypto{{{flag}}}")

# Pwn library XOR operation
xor_result: bytes = pwn.xor(raw_bits, XOR_KEY)
flag: str = xor_result.decode()
print(f"Flag: crypto{{{flag}}}")
