from itertools import pairwise
import requests
import logging
import pwn

URL = "https://aes.cryptohack.org/ecbcbcwtf"
BLOCK_SIZE = 16 # bytes

def decrypt(ciphertext: bytes) -> bytes:
  r = requests.get(f"{URL}/decrypt/{ciphertext.hex()}")
  plaintext_hex = r.json()["plaintext"]
  return bytes.fromhex(plaintext_hex)

def encrypt_flag() -> bytes:
  r = requests.get(f"{URL}/encrypt_flag")
  ciphertext_hex = r.json()["ciphertext"]
  return bytes.fromhex(ciphertext_hex)

def split_blocks(ciphertext: bytes) -> list[bytes]:
  return [
    ciphertext[i: (i + BLOCK_SIZE)]
    for i in range(0, len(ciphertext), BLOCK_SIZE)
  ]

if __name__ == "__main__":
  encrypted_flag = encrypt_flag()
  cipher_blocks = split_blocks(encrypted_flag)
  flag = b''.join(
    pwn.xor(c0, decrypt(c1))
    for c0, c1 in pairwise(cipher_blocks)
  )
  print("FLAG:", flag)
