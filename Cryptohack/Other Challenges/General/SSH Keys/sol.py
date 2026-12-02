from Crypto.PublicKey import RSA
from pathlib import Path

parent_dir = Path(__file__).parent
pem_file: Path = parent_dir / "bruce_rsa.pub"
with pem_file.open(mode='br') as file:
  contents: bytes = file.read()
key = RSA.import_key(contents)

print(key.n)