import pwn

SECRET = 0xd3770d6251b31be2

# nc candy-mountain.picoctf.net 51609
HOST = "candy-mountain.picoctf.net"
PORT = 51609

def get_flag() -> bytes:
  with pwn.remote(HOST, PORT) as conn:
    conn.recvline(); conn.sendline()
    conn.recvline(); conn.sendline()

    conn.recvlines(4)
    conn.sendline(str(SECRET).encode())
    return conn.recvline()

if __name__ == "__main__":
  print("FLAG:", get_flag())
