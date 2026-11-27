
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

keys_dir = Path("keys")
keys_dir.mkdir(exist_ok=True)

aes_key = AESGCM.generate_key(bit_length=256)

(keys_dir / "aes_key.bin").write_bytes(aes_key)

print("AES-256 key generated successfully")
print(f"Key size: {len(aes_key)} bytes")
print(f"Key size: {len(aes_key) * 8} bits")
