from Crypto.Cipher import AES
import pwn

BLOCK_SIZE: int = 16
IV: bytes = b"abcdefgh" * 2
KEY: bytes = b"12345678" * 2
MESSAGE: bytes = b"Length doesn't matter"

OFB = AES.new(KEY, AES.MODE_OFB, IV)
ECB = AES.new(KEY, AES.MODE_ECB)

def encrypt_aes_ofb(plaintext: bytes) -> bytes:
  keystream: bytes = b''
  feedback: bytes = IV
  for i in range(len(plaintext) // BLOCK_SIZE + 1):
    feedback = ECB.encrypt(feedback)
    keystream += feedback
  return pwn.xor(plaintext, keystream[:len(plaintext)])

def decrypt(ciphertext: bytes) -> bytes:
  ofb = AES.new(KEY, AES.MODE_OFB, IV)
  zeros: bytes = b'\x00' * len(ciphertext)
  keystream: bytes = ofb.encrypt(zeros)
  return pwn.xor(ciphertext, keystream)

encrypted: bytes = OFB.encrypt(MESSAGE)
print("PyCryptodome AES OFB encryption:", encrypted)
print("Custom AES OFB encryption:", encrypt_aes_ofb(MESSAGE))
print("Decryption:", decrypt(encrypted))
