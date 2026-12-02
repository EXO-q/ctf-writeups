from collections.abc import Callable
from pathlib import Path
from math import gcd

data = Path(__file__).parent / "data.txt"
variables: dict[str, int] = dict()
with data.open(mode='r', encoding='utf-8') as f:
  for name in ['N', 'e1', 'e2', 'c1', 'c2']:
    pref: str = name + ' = '
    value = int(f.readline().removeprefix(pref).strip())
    variables[name] = value

c1: int = variables['c1']
c2: int = variables['c2']
e1: int = variables['e1']
e2: int = variables['e2']
N: int = variables['N']

LegendreSymbol = Callable[[int, int], int]
get_legendre: LegendreSymbol = lambda n, p: pow(n, (p - 1) // 2, p)

E: int = e1 * e2
ra: int = (pow(7, E, N) * pow(c1, e2, N) - pow(3, E, N) * pow(c2, e1, N)) % N
rb: int = (pow(5, E, N) * pow(c1, e2, N) - pow(2, E, N) * pow(c2, e1, N)) % N

print("p =", gcd(ra, N))
print("q =", gcd(rb, N))
