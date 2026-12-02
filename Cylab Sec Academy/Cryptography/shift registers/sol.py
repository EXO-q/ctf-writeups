from Crypto.Util.number import bytes_to_long, long_to_bytes
from itertools import pairwise
import pwn

def lfsr_step(num: int) -> int:
    b7: int = (num >> 7) & 1
    b5: int = (num >> 5) & 1
    b4: int = (num >> 4) & 1
    b3: int = (num >> 3) & 1

    feedback: int = b7 ^ b5 ^ b4 ^ b3
    return (feedback << 7) | (num >> 1)

encrypted_flag: bytes = bytes.fromhex(
    "21c1b705764e4bfdafd01e0bfdbc38d5eadf92991cdd347064e37444e517d661cea9"
)
flag_prefix: bytes = b"picoCTF{"
prefix_length: int = len(flag_prefix)
key_stream: list[int] = [
    flag_b ^ pref_b for flag_b, pref_b in
    zip(encrypted_flag[:prefix_length], flag_prefix)
]

print("Previous analysis:")
for byte1, byte2 in pairwise(key_stream):
    is_next: bool = lfsr_step(byte1) == byte2
    print(f"{byte1:08b} -> {byte2:08b} ({is_next})")

key: int = key_stream[-1]
decrypted_bytes: bytearray = bytearray()
for b in encrypted_flag[prefix_length:]:
    key = lfsr_step(key)
    decrypted_bytes.append(b ^ key)

flag: bytes = flag_prefix + decrypted_bytes
print("Flag:", flag.decode())
