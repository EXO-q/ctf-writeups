from pathlib import Path
from collections.abc import Callable

import hashlib
import pwn

W_DIR = Path(__file__).parent
HASH_SOURCE: Path = W_DIR / "level5.hash.bin"
FLAG_SOURCE: Path = W_DIR / "level5.flag.txt.enc"
DICT_SOURCE: Path = W_DIR / "dictionary.txt"

with HASH_SOURCE.open("rb") as f:
    HASHED_PASSWD: bytes = f.read()

with FLAG_SOURCE.open("rb") as f:
    ENCRYPTED_FLAG: bytes = f.read()

with DICT_SOURCE.open("rb") as f:
    raw: bytes = f.read().strip()
    POSSIBLES: list[bytes] = raw.splitlines()

md5_hash: Callable[[bytes], bytes] = lambda passwd: hashlib.md5(passwd).digest()

for i, possible_passwd in enumerate(POSSIBLES, 1):
    hashed_possible = md5_hash(possible_passwd)
    print(f"{i}. Intentando {hashed_possible}...", end=" ")

    if hashed_possible == HASHED_PASSWD:
        print("Clave encontrada! =>", possible_passwd)
        print("==> FLAG:", pwn.xor(ENCRYPTED_FLAG, possible_passwd))
        break
    else:
        print("No era esta clave.")