import requests

URL = "https://aes.cryptohack.org/symmetry"
BLOCK_SIZE = 16

def encrypt(plaintext: bytes, iv: bytes) -> bytes:
  r = requests.get(f"{URL}/encrypt/{plaintext.hex()}/{iv.hex()}")
  ciphertext_hex = r.json()["ciphertext"]
  return bytes.fromhex(ciphertext_hex)

def encrypt_flag() -> tuple[bytes, bytes]:
  r = requests.get(f"{URL}/encrypt_flag")
  ciphertext_hex = r.json()["ciphertext"]
  ciphertext = bytes.fromhex(ciphertext_hex)
  return ciphertext[:BLOCK_SIZE], ciphertext[BLOCK_SIZE:]

if __name__ == "__main__":
  iv, encrypted_flag = encrypt_flag()
  flag = encrypt(encrypted_flag, iv)
  print("FLAG:", flag)
