from collections.abc import Callable
from pathlib import Path

output = Path(__file__).parent / "output.txt"
with output.open(mode='r', encoding='utf-8') as f:
  content: str = f.read().strip()
  int_codes: list[int] = [
    int(item.strip(" []"))
    for item in content.split(',')
  ]

a: int = 288260533169915
p: int = 1007621497415251

LegendreSymbol = Callable[[int, int], int]
get_legendre: LegendreSymbol = lambda n, p: pow(n, (p - 1) // 2, p)

print("* (a / p) =", get_legendre(a, p)) # Bit is 1
print("* (a^e / p) =", get_legendre(pow(a, 100, p), p))
print("* (-1 / p) =", get_legendre((p - 1), p)) # Bit is 0

bits: str = ''.join(
  '1' if get_legendre(code, p) == 1 else '0'
  for code in int_codes
)
chars_bits: list[str] = [
  ''.join(bits[i: (i + 8)])
  for i in range(0, len(bits), 8)
]
flag: str = ''.join(
  chr(int(byte, base=2))
  for byte in chars_bits
)
print("Flag:", flag)
