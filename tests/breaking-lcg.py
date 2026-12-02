from itertools import combinations
from math import gcd
import random

class LCG:
  def __init__(self,
               a: int = 297748,
               b: int = 47,
               n: int = 23841) -> None:
    self.x = random.randint(1, (n - 1))
    self.a = a
    self.b = b
    self.n = n

  def next(self) -> int:
    self.x = (self.a * self.x + self.b) % self.n
    return self.x

if __name__ == "__main__":
  lcg = LCG()
  x = [lcg.next() for _ in range(10)]

  congruences = combinations([
    (
      x[i] * x[i - 2] - x[i - 1] * x[i - 1],
      x[i - 2] - x[i - 1]
    )
    for i in range(2, len(x))
  ], 2)

  multiples = []
  for cong1, cong2 in congruences:
    # u1 = v1 * b (mod n)
    u1, v1 = cong1
    # u2 = v2 * b (mod n)
    u2, v2 = cong2
    # u1 * v2 - u2 * v1 = 0 (mod n)
    multiples.append(u1 * v2 - u2 * v1)

  print("Multiples:", multiples)
  print("n =", gcd(*multiples))
