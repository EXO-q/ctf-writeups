from string import ascii_lowercase, digits
import requests
import logging

URL = "https://aes.cryptohack.org/ecb_oracle"
CHARSET = digits + "_{}" + ascii_lowercase
BLOCK_SIZE = 16 # bytes

logging.basicConfig(
  level=logging.DEBUG,
  format="[%(levelname)s] %(message)s"
)
log = logging.getLogger(__name__)
logging.getLogger("urllib3").setLevel(logging.WARNING)

def encrypt(plaintext: bytes) -> bytes:
  r = requests.get(f"{URL}/encrypt/{plaintext.hex()}")
  ciphertext_hex = r.json()["ciphertext"]
  return bytes.fromhex(ciphertext_hex)

def find_flag_len() -> int:
  prefix_padding = b'a'
  base_len = enc_len = len(encrypt(prefix_padding))
  while base_len == enc_len:
    prefix_padding += b'a'
    enc_len = len(encrypt(prefix_padding))
  return base_len - len(prefix_padding)

def find_next_byte(known: bytes) -> bytes:
  known_len = len(known)
  block_start = ((known_len + 1) // BLOCK_SIZE) * BLOCK_SIZE
  padding = b'a' * (BLOCK_SIZE - ((known_len + 1) % BLOCK_SIZE))
  target_block = encrypt(padding)[
    block_start: (block_start + BLOCK_SIZE)
  ]

  log.info("Searching for the next unknown byte...")
  log.info("Known bytes (%d): %r", known_len, known)
  log.info("Padding length: %d bytes", len(padding))
  log.debug("Target block (%d): %s", block_start, target_block.hex())

  for ch in CHARSET:
    candidate = encrypt(padding + known + ch.encode())
    candidate_block = candidate[
      block_start: (block_start + BLOCK_SIZE)
    ]
    if target_block == candidate_block:
      log.info("Match found: %r (%s)", ch, candidate_block.hex())
      return ch.encode()
    log.debug("Trying %r -> no match (%s)", ch, candidate_block.hex())

  log.info("No matching byte found.")
  return b''

if __name__ == "__main__":
  flag: bytes = b""
  while not flag.endswith(b"}"):
    flag = flag + find_next_byte(flag)
  print("FLAG:", flag)
