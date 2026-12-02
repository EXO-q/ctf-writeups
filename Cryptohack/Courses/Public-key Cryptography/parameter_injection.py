from Crypto.Util.Padding import unpad
from Crypto.Cipher import AES

import hashlib
import json
import pwn

# socket.cryptohack.org 13371
HOST = "socket.cryptohack.org"
PORT = 13371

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

def intercept_cipher(b: int = 0x01) -> dict[str, str]:
  with pwn.remote(HOST, PORT) as conn:
    conn.recvuntil(b"Intercepted from Alice: ")
    alice_exchange = json.loads(conn.recvline())

    conn.recvuntil(b"Send to Bob: ")
    conn.sendline(json.dumps(alice_exchange).encode())

    p = int(alice_exchange["p"], 0)
    g = int(alice_exchange["g"], 0)
    B = pow(g, b, p)

    conn.recvuntil(b"Send to Alice: ")
    bob_exchange = {"B": hex(B)}
    conn.sendline(json.dumps(bob_exchange).encode())

    conn.recvuntil(b"Intercepted from Alice: ")
    cipher_params = json.loads(conn.recvline())

  A = int(alice_exchange["A"], 0)
  cipher_params["shared_secret"] = hex(pow(A, b, p))
  return cipher_params

if __name__ == "__main__":
  cipher_params = intercept_cipher(b=0x10)
  ss = int(cipher_params["shared_secret"], 0)
  iv = bytes.fromhex(cipher_params["iv"])
  c = bytes.fromhex(cipher_params["encrypted_flag"])
  flag = decrypt_flag(ss, iv, c)
  print("FLAG:", flag)
