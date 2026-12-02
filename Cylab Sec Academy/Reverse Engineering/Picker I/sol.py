import pwn

# nc saturn.picoctf.net 55538
HOST = "saturn.picoctf.net"
PORT = 59233

def get_flag() -> bytes:
  with pwn.remote(HOST, PORT) as conn:
    conn.sendafter(b"==> ", b"win\n")
    result = conn.recvline().strip()
    return bytes(
      int(code, 0) for code in result.split(b' ')
    )

if __name__ == "__main__":
  print("FLAG:", get_flag())
