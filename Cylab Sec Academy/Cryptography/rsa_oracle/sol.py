from Crypto.Util.number import GCD
import pwn

HOST = "titan.picoctf.net"
PORT = 63444

encrypted_passwd = 2575135950983117315234568522857995277662113128076071837763492069763989760018604733813265929772245292223046288098298720343542517375538185662305577375746934
e = 0x10001

def encrypt(plaintext: bytes) -> int:
  with pwn.remote(HOST, PORT) as conn:
    conn.recvuntil(b"E --> encrypt D --> decrypt.")
    conn.sendline(b'E')
    conn.recvuntil(b": ")
    conn.sendline(plaintext)
    conn.recvuntil(b"ciphertext (m ^ e mod n) ")
    return int(conn.recvline())

def decrypt(ciphertext: int) -> bytes:
  with pwn.remote(HOST, PORT) as conn:
    conn.recvuntil(b"E --> encrypt D --> decrypt.")
    conn.sendline(b'D')
    conn.recvuntil(b": ")
    conn.sendline(str(ciphertext).encode())
    conn.recvuntil(b"decrypted ciphertext as hex (c ^ d mod n): ")
    return bytes.fromhex(conn.recvline().decode().strip())

def get_n() -> int:
  c2 = encrypt(b'\x02')
  c3 = encrypt(b'\x03')
  return GCD(pow(2, e) - c2, pow(3, e) - c3)

if __name__ == "__main__":
  from Crypto.Util.number import long_to_bytes, bytes_to_long, inverse
  from pathlib import Path

  n = get_n()
  message = b"Test"
  m = bytes_to_long(message)
  assert pow(m, e, n) == encrypt(message)

  f = 3
  f_inv = inverse(f, n)
  enc_f = pow(f, e, n)
  combined = bytes_to_long(decrypt(encrypted_passwd * enc_f))
  passwd = long_to_bytes((combined * f_inv) % n)

  print("Password:", passwd)
  Path("password.txt").write_bytes(passwd)
