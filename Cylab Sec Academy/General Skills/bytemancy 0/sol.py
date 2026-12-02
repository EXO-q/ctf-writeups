import pwn

# nc candy-mountain.picoctf.net 53458
HOST = "candy-mountain.picoctf.net"
PORT = 53458

if __name__ == "__main__":
  char = chr(101).encode()
  with pwn.remote(HOST, PORT) as conn:
    conn.recvuntil(b"==> ")
    conn.sendline(char * 3)
    print(conn.recvline())
