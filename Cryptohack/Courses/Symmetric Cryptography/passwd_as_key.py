ENCRYPTED: bytes = bytes.fromhex("c92b7734070205bdf6c0087a751466ec13ae15e6f1bcdd3f3a535ec0f4bbae66")

from collections.abc import Callable
from Crypto.Cipher import AES
import hashlib

with open("/usr/share/dict/words", 'r') as f:
  words: list[str] = [w.strip() for w in f.readlines()]

def decrypt(ciphertext: bytes, key: bytes) -> bytes:
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.decrypt(ciphertext)

MD5Function = Callable[[str], bytes]
md5_digest: MD5Function = lambda h: hashlib.md5(h.encode()).digest()

for possible_passwd in words:
    passwd_hash: bytes = md5_digest(possible_passwd)
    try:
       plaintext: bytes = decrypt(ENCRYPTED, passwd_hash)
       if plaintext.startswith(b"crypto{"):
          print("Password:", possible_passwd)
          print("Flag:", plaintext)
    except UnicodeDecodeError:
       pass
