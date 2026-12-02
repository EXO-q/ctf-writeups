a: int = 66528
b: int = 52920

def gcd(num1: int, num2: int) -> int:
  while True:
    res: int = num1 % num2
    num1, num2 = num2, res
    if num2 == 0:
      return num1

print("gcd(12, 8) =", gcd(12, 8))
print(f"gcd({a}, {b}) = {gcd(a, b)}")
