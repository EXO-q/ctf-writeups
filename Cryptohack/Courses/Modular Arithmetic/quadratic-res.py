INTS: list[int] = [14, 6, 11]
p: int = 29

def mod_sqrt(num: int, base: int) -> int:
  for i in range(1, base):
    if (i ** 2) % base == num:
      return i
  else:
    return 0

for i in INTS:
  result: int = mod_sqrt(i, p)
  if result != 0:
    print(f"{result}² (mod {p}) = {i}")
