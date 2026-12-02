from dataclasses import dataclass
import json

from Crypto.Util.number import long_to_bytes
from sage.all import crt
from gmpy2.gmpy2 import iroot
import pwn

# nc 154.57.164.82 32710
HOST = "154.57.164.82"
PORT = 32710

# Public exp
E = 5

@dataclass(frozen=True)
class Capsule:
  c: int
  n: int
  e: int = E

def get_capsules(times: int) -> list[Capsule]:
  capsules = []
  with pwn.remote(HOST, PORT) as conn:
    for _ in range(times):
      conn.sendlineafter(b"(Y/n) ", b'Y')
      capsule_info = json.loads(conn.recvline())
      capsules.append(Capsule(
        c=int(capsule_info["time_capsule"], 16),
        n=int(capsule_info["pubkey"][0], 16)
      ))
    conn.sendlineafter(b"(Y/n) ", b'n')
  return capsules

# Hastad's Broadcast Attack
def get_flag(capsules: list[Capsule]) -> bytes:
  residues = [cap.c for cap in capsules]
  modules = [cap.n for cap in capsules]

  result = crt(residues, modules)
  m, is_exact = iroot(result, E)
  assert is_exact
  return long_to_bytes(m)

if __name__ == "__main__":
  capsules = get_capsules(5)
  print("FLAG:", get_flag(capsules))
