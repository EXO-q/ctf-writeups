from Crypto.Util.number import long_to_bytes
import hashlib

def get_birthday_collision():
  seen = dict()
  i = 0
  while True:
    msg = long_to_bytes(i)
    h = hashlib.sha256(msg).digest()[1:6]
    
    if h in seen:
      return seen[h], msg
    
    seen[h] = msg
    i += 1
    
    if i % 100000 == 0:  # Progreso cada 100k
        print(f"Intentos: {i}")

p1, p2 = get_birthday_collision()
print(p1.hex(), p2.hex())
