from Crypto.Cipher import AES
from hashlib import sha256

def decrypt(ciphertext: str):
  timestamp: int = 1770242633
  key = sha256(str(timestamp).encode()).digest()[:16]
  cipher = AES.new(key, AES.MODE_ECB)
  plaintext: bytes = cipher.decrypt(bytes.fromhex(ciphertext))
  return plaintext.rstrip(b'\x00').decode()

print("Flag:", decrypt("6d8330b05a68848fdf4b7ab057cd6eb070810e3febd76872b4a5e7627221a396"))
