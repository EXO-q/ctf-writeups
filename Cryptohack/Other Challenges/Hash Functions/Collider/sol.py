import hashlib

# socket.cryptohack.org 13389
HOST = "socket.cryptohack.org"
PORT = 13389

HASH_COLLISION = (
  b"TEXTCOLLBYfGiJUETHQ4hAcKSMd5zYpgqf1YRDhkmxHkhPWptrkoyz28wnI9V0aHeAuaKnak",
  b"TEXTCOLLBYfGiJUETHQ4hEcKSMd5zYpgqf1YRDhkmxHkhPWptrkoyz28wnI9V0aHeAuaKnak"
)

def test_collision() -> bool:
  hash1 = hashlib.md5(HASH_COLLISION[0]).hexdigest()
  hash2 = hashlib.md5(HASH_COLLISION[1]).hexdigest()
  return hash1 == hash2

if __name__ == "__main__":
  import pwn
  import json

  with pwn.remote(HOST, PORT) as conn:
    conn.recvline()
    new_doc_json = {"document": HASH_COLLISION[0].hex()}
    conn.sendline(json.dumps(new_doc_json).encode())
    conn.recvline()
    collision_json = {"document": HASH_COLLISION[1].hex()}
    conn.sendline(json.dumps(collision_json).encode())
    print(conn.recvline())
