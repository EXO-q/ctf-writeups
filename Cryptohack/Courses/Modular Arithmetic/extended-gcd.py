p: int = 56 # 26513
q: int = 58 # 32321

def ext_gcd(num1: int, num2: int) -> tuple[int, int, int]:
  r0, r1 = num1, num2
  x0, x1, y0, y1 = 1, 0, 0, 1

  while True:
    q, r2 = divmod(r0, r1)

    if r2 == 0:
      return x1, y1, r1

    x2: int = x0 - x1 * q
    y2: int = y0 - y1 * q

    x0, x1 = x1, x2
    y0, y1 = y1, y2
    r0, r1 = r1, r2

a, b, gcd = ext_gcd(p, q)
print(f"({b}) * {p} + ({a}) * {q} = {gcd}")
