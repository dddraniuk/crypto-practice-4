from pathlib import Path
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

message_path = Path("message.txt")
key_path = Path("keys/aes_key.bin")
encrypted_path = Path("message.enc")

plaintext = message_path.read_bytes()
aes_key = key_path.read_bytes()

nonce = os.urandom(12)

aes = AESGCM(aes_key)
ciphertext = aes.encrypt(
    nonce,
    plaintext,
    None
)

encrypted_path.write_bytes(ciphertext)

print("Message encrypted successfully")
print(f"Original file size: {len(plaintext)} bytes")
print(f"Encrypted file size: {len(ciphertext)} bytes")
print(f"Nonce (hex): {nonce.hex()}")
