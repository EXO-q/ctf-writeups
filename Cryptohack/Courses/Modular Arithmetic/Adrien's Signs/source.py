from random import randint

a = 288260533169915
p = 1007621497415251 # ¿Prime? module

FLAG = b'crypto{????????????????????}'

def encrypt_flag(flag):
    ciphertext = []
    # Each character of the flag is translated to binary
    plaintext = ''.join([bin(i)[2:].zfill(8) for i in flag])

    for b in plaintext:
        e = randint(1, p) # Random exponential
        n = pow(a, e, p)
        if b == '1':
            ciphertext.append(n)
        else:
            n = -n % p
            ciphertext.append(n)
    return ciphertext

