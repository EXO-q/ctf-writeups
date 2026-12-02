import pwn

encrypted_flag = bytes.fromhex("134af6e1297bc4a96f6a87fe046684e8047084ee046d84c5282dd7ef292dc9")
prefix = b"HTB{"
key = pwn.xor(encrypted_flag[:4], prefix)
flag = pwn.xor(encrypted_flag, key)
print("FLAG:", flag)
