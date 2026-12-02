from Crypto.Util.number import inverse, long_to_bytes
from sage.all import factor

n = 984994081290620368062168960884976209711107645166770780785733
e = 65537
ct = 948553474947320504624302879933619818331484350431616834086273

n_factors = factor(n)
p = n_factors[0][0]
q = n_factors[1][0]
assert p * q == n

phi = (p - 1) * (q - 1)
d = inverse(e, phi)
m = pow(ct, d, n)
flag = long_to_bytes(m)

print("FLAG:", flag)
