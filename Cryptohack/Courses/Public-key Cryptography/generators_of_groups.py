import sympy

p = 28151
phi = p - 1
factors = dict(sympy.factorint(phi))

generators = []
for g in range(2, p):
  for f in factors.keys():
    if pow(g, phi // f, p) == 1:
      break
  else:
    generators.append(g)

print(generators)
