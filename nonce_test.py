from pathlib import Path
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

aes_key = Path("keys/aes_key.bin").read_bytes()
plaintext = Path("message.txt").read_bytes()

aes = AESGCM(aes_key)

nonce1 = os.urandom(12)
ciphertext1 = aes.encrypt(nonce1, plaintext, None)

nonce2 = os.urandom(12)
ciphertext2 = aes.encrypt(nonce2, plaintext, None)

Path("message_encryption_1.bin").write_bytes(ciphertext1)
Path("message_encryption_2.bin").write_bytes(ciphertext2)

print("First encryption:")
print(f"Nonce 1: {nonce1.hex()}")

print("\nSecond encryption:")
print(f"Nonce 2: {nonce2.hex()}")

print("\nComparison:")
print(f"Ciphertexts are identical: {ciphertext1 == ciphertext2}")
print(f"Nonces are identical: {nonce1 == nonce2}")
