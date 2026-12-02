from Crypto.PublicKey import RSA
from pathlib import Path

parent_dir = Path(__file__).parent
pem_file: Path = parent_dir / "privacy_enhanced_mail.pem"
with pem_file.open(mode='br') as file:
  contents: bytes = file.read()
key = RSA.import_key(contents)

print(key.d)