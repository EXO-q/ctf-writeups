CIPHERTEXT: str = "furvvlqjwkhuxelfrqslandktj"

MAX_ASCII: str = ord('z')
MIN_ASCII: str = ord('a')

def caesar_brute_force(ciphertext: str) -> list[str]:
    return [
        ''.join(
            chr(MIN_ASCII + (ord(c) + offset) % (MAX_ASCII - MIN_ASCII + 1))
            for c in CIPHERTEXT
        )
        for offset in range(1, 26)
    ]

from pprint import pprint
pprint(caesar_brute_force(CIPHERTEXT))