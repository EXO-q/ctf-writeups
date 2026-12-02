import requests
import pwn

URL = "https://aes.cryptohack.org/flipping_cookie"
BLOCK_SIZE = 16 # bytes

def check_admin(cookie: bytes, iv: bytes) -> str:
  r = requests.get(f"{URL}/check_admin/{cookie.hex()}/{iv.hex()}")
  hex_result = r.json().get("flag", "Missing permissions")
  return hex_result

def get_cookie() -> tuple[bytes, bytes]:
  r = requests.get(f"{URL}/get_cookie")
  cookie_info_hex = r.json()["cookie"]
  cookie_info = bytes.fromhex(cookie_info_hex)
  return cookie_info[:BLOCK_SIZE], cookie_info[BLOCK_SIZE:]

if __name__ == "__main__":
  iv, cookie = get_cookie()

  indx1, indx2 = 6, 11
  modified = pwn.xor(
    b'True;', b'False', iv[indx1: indx2]
  )
  new_iv = iv[:indx1] + modified + iv[indx2:]
  
  flag = check_admin(cookie, new_iv)
  print("FLAG:", flag)
