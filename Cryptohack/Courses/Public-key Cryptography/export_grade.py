from Crypto.Util.Padding import unpad
from Crypto.Cipher import AES
from discretelog import pollard_rho_dlg

import logging
import hashlib
import json
import pwn

logging.basicConfig(
  level=logging.DEBUG,
  format="[%(levelname)s] %(message)s"
)
log = logging.getLogger(__name__)
logging.getLogger('pwnlib').setLevel(logging.CRITICAL)

# socket.cryptohack.org 13379
HOST = "socket.cryptohack.org"
PORT = 13379

def is_pkcs7_padded(message: bytes) -> bool:
  padding = message[-message[-1]:]
  return all(
    padding[i] == len(padding)
    for i in range(0, len(padding))
  )

def decrypt_flag(shared_secret: int,
                 iv: bytes,
                 ciphertext: bytes) -> str:
  # Derive AES key from shared secret
  sha1 = hashlib.sha1()
  sha1.update(str(shared_secret).encode('ascii'))
  key = sha1.digest()[:16]
  # Decrypt flag
  cipher = AES.new(key, AES.MODE_CBC, iv)
  plaintext = cipher.decrypt(ciphertext)

  if is_pkcs7_padded(plaintext):
    return unpad(plaintext, 16).decode('ascii')
  else:
    return plaintext.decode('ascii')

def intercept_cipher() -> dict[str, str]:
  with pwn.remote(HOST, PORT) as conn:
    conn.recvuntil(b"Send to Bob: ")
    negotiation_params = {"supported": ["DH64"]}
    conn.sendline(json.dumps(negotiation_params).encode())
    conn.recvuntil(b"Intercepted from Bob: ")
    bob_response = conn.recvline()
    conn.recvuntil(b"Send to Alice: ")
    conn.sendline(bob_response)
    log.debug("Negotiation between Alice and Bob succeded.")

    conn.recvuntil(b"Intercepted from Alice: ")
    alice_exchange = json.loads(conn.recvline())
    log.debug("Alice key exchanged done.")

    conn.recvuntil(b"Intercepted from Bob: ")
    bob_exchange = json.loads(conn.recvline())
    log.debug("Bob key exchanged done.")

    conn.recvuntil(b"Intercepted from Alice: ")
    cipher_params = json.loads(conn.recvline())
    log.debug("AES CBC Cipher parameters intercepted.")

  g = int(alice_exchange["g"], 0)
  p = int(alice_exchange["p"], 0)
  A = int(alice_exchange["A"], 0)
  log.info(f"g = {g}")
  log.info(f"p = {p}")
  log.info(f"A = {A}")
  # a = 5393946398673025484
  a = pollard_rho_dlg(g, A, p, DEBUG=True)

  B = int(bob_exchange["B"], 0)
  log.info(f"B = {B}")
  cipher_params["shared_secret"] = hex(pow(B, a, p))
  return cipher_params

if __name__ == "__main__":
  cipher_params = intercept_cipher()
  ss = int(cipher_params["shared_secret"], 0)
  iv = bytes.fromhex(cipher_params["iv"])
  c = bytes.fromhex(cipher_params["encrypted_flag"])
  flag = decrypt_flag(ss, iv, c)
  print("FLAG:", flag)
