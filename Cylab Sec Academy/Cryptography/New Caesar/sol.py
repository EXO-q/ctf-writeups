from string import ascii_lowercase
from itertools import batched

LOWERCASE_OFFSET: str = ord("a")
ALPHABET: str = ascii_lowercase[:16]

def b16_decode(ciphertext: str) -> str:
	decrypted: str = ""
	for c1, c2 in batched(ciphertext, 2):
		first_index: int = ALPHABET.find(c1)
		last_index: int = ALPHABET.find(c2)
		
		first_bin: str = bin(first_index)[2:].zfill(4)
		last_bin: str = bin(last_index)[2:].zfill(4)
		ascii: int = int(first_bin + last_bin, 2)
		decrypted += chr(ascii)
	return decrypted

def deshift(c: str, k: str) -> str:
	c_index: int = ord(c) - LOWERCASE_OFFSET
	offset: int = ord(k) - LOWERCASE_OFFSET
	return ALPHABET[(c_index - offset) % len(ALPHABET)]

ENCRYPTED_CONTENT: str = "fegdeogdgecoeocgcgchcfcffccfca"

possibles: list[str] = [
	b16_decode(
		''.join(
			deshift(c, k)
			for c in ENCRYPTED_CONTENT
		)
	)
    for k in ALPHABET
]

from pprint import pprint
pprint(possibles)