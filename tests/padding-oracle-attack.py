from Crypto.Util.Padding import pad, unpad
from Crypto.Util.number import long_to_bytes
from Crypto.Cipher import AES
import pwn

KEY: bytes = b"01" * 8
IV: bytes = b"10" * 8
MESSAGE: bytes = b"Test_message" # 12 bytes
CIPHER = AES.new(KEY, AES.MODE_CBC, IV)

padded_m = pad(MESSAGE, AES.block_size)
ciphertext = CIPHER.encrypt(padded_m)

print("PLAINTEXT INFORMATION")
print("Original message:", MESSAGE)
print("Padded message:", padded_m)

def is_padding_valid(ciphertext: bytes, iv: bytes) -> bool:
  cipher = AES.new(KEY, AES.MODE_CBC, iv)
  try:
    plaintext = cipher.decrypt(ciphertext)
    unpadded_p = unpad(plaintext, AES.block_size)
  except ValueError:
    return False
  else:
    return True

def get_paddding_size(previous: bytes,
                      target: bytes,
                      iv: bytes) -> int:
  for i in range(256): # Byte possible values
    forged_byte: bytes = long_to_bytes(i)
    forged_previous: bytes = previous[:-2] + b'\xFF' + forged_byte
    forged_ciphertext: bytes = forged_previous + target

    if is_padding_valid(forged_ciphertext, iv):
      return (1 ^ i) ^ previous[-1]
  return 0

def find_byte(known_suffix: bytes,
              previous: bytes,
              target: bytes,
              iv: bytes) -> bytes:
  padding_value: int = len(known_suffix) + 1
  forged_padding: bytes = bytes(padding_value for _ in range(len(known_suffix)))

  for i in range(256): # Byte possible values
    forged_byte: bytes = long_to_bytes(i)
    forged_suffix: bytes = pwn.xor(known_suffix, forged_padding, previous[(1 - padding_value):])
    forged_previous: bytes = previous[:-(padding_value)] + forged_byte + forged_suffix
    forged_ciphertext: bytes = forged_previous + target

    if is_padding_valid(forged_ciphertext, iv):
      return long_to_bytes((padding_value ^ i) ^ previous[-padding_value])
  return b'\x00'

size: int = get_paddding_size(IV, ciphertext, IV)
suffix: bytes = bytes(size for _ in range(size))
print(suffix)
for _ in range(12):
  suffix = find_byte(suffix, IV, ciphertext, IV) + suffix
  print(suffix)
