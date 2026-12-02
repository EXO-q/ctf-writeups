KEY = 123
N = 256

def decrypt(ciphertext: bytes) -> bytes:
  inv = pow(KEY, -1, N)
  return bytes(
    ((c - 18) * inv) % N
    for c in ciphertext
  )

if __name__ == "__main__":
  from pathlib import Path
  ciphertext_hex = Path("msg.enc").read_text()
  plaintext = decrypt(bytes.fromhex(ciphertext_hex))
  print(plaintext.decode())
