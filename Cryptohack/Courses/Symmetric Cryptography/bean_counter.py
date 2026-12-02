from pathlib import Path
import requests
import pwn

URL = "https://aes.cryptohack.org/bean_counter"
PNG_HEADER = bytes.fromhex(
  "89 50 4E 47 0D 0A 1A 0A"
  "00 00 00 0D 49 48 44 52"
)

def encrypt() -> bytes:
  r = requests.get(f"{URL}/encrypt")
  ciphertext_hex = r.json()["encrypted"]
  return bytes.fromhex(ciphertext_hex)

if __name__ == "__main__":
  encrypted_png = encrypt()
  encrypted_nonce = pwn.xor(
    PNG_HEADER, encrypted_png[:len(PNG_HEADER)]
  )
  png_bytes = pwn.xor(encrypted_png, encrypted_nonce)
  Path("bean_flag.png").write_bytes(png_bytes)
