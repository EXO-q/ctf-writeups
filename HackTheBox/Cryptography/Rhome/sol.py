from Crypto.Util.number import long_to_bytes
from sage.all import IntegerModRing, Mod, discrete_log
from analysis import get_key, decrypt
import pwn

# nc 154.57.164.82 30841
HOST = "154.57.164.82"
PORT = 30841

def get_params() -> dict[str, int]:
  variables = ["p", "g", "A", "B"]
  with pwn.remote(HOST, PORT) as conn:
    conn.sendlineafter(b"> ", b"1")
    params = {
      k: int(v.removeprefix(f"{k} = ".encode()))
      for k, v in zip(variables, conn.recvlines(4))
    }
    conn.sendlineafter(b"> ", b"3")
    hex_encrypted = conn.recvline().removeprefix(b"encrypted = ").decode()
    params["ciphertext"] = int(hex_encrypted, 16)
  return params

def get_shared_secret(g: int, p: int, A: int, B: int) -> int:
  R = IntegerModRing(p)
  o = R(g).multiplicative_order()
  a = discrete_log(Mod(A, p), Mod(g, p), ord=o)
  return pow(B, a, p)

if __name__ == "__main__":
  from pprint import pprint
  dh_params = get_params()
  ciphertext = long_to_bytes(dh_params["ciphertext"])

  ss = get_shared_secret(
    g=dh_params["g"],
    p=dh_params["p"],
    A=dh_params["A"],
    B=dh_params["B"]
  )
  flag = decrypt(
    key=get_key(ss),
    ciphertext=ciphertext
  )
  print("FLAG:", flag)
