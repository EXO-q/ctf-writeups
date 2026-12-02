from factordb.factordb import FactorDB
from Crypto.Util.number import inverse, long_to_bytes

c: int = 15341890103764929939105506004034128738090325640037083301857608662849501626260517
n: int = 948406957756830799684818171639547165784816468744946013083947881743680617123566349
e: int = 65537

f = FactorDB(n)
f.connect()

p, q = f.get_factor_list()
d: int = inverse(e, (p - 1) * (q - 1))
m: int = pow(c, d, n)

print(long_to_bytes(m)[::-1])