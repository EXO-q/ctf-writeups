import hashlib

USERNAME: bytes = b"BENNETT"
USER_HASH: str = hashlib.sha256(USERNAME).hexdigest()
KEY_HASH_MATCHES: list[int] = [
    4, 5, 3, 6, 2, 7, 1, 8
]

FIRST_PART: str = "picoCTF{1n_7h3_kk3y_of_"
HIDDEN_LEN: int = 8

hidden_part: str = ""
for index in range(HIDDEN_LEN):
    index: int = KEY_HASH_MATCHES[index]
    hidden_part += USER_HASH[index]

print("FLAG:", FIRST_PART + hidden_part + "}")
