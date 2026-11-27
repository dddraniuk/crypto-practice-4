from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

keys_dir = Path("keys")

aes_key = (keys_dir / "aes_key.bin").read_bytes()

eve_public_key = serialization.load_pem_public_key(
    (keys_dir / "eve_public.pem").read_bytes()
)

encrypted_aes_key = eve_public_key.encrypt(
    aes_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

Path("aes_key_encrypted_for_eve.bin").write_bytes(encrypted_aes_key)

print("Alice encrypted AES key with the substituted public key")

bob_private_key = serialization.load_pem_private_key(
    (keys_dir / "bob_private.pem").read_bytes(),
    password=None
)

eve_private_key = serialization.load_pem_private_key(
    (keys_dir / "eve_private.pem").read_bytes(),
    password=None
)

try:
    bob_private_key.decrypt(
        encrypted_aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    print("Bob: AES key decrypted successfully")
except ValueError:
    print("Bob: AES key decryption failed")

try:
    recovered_key = eve_private_key.decrypt(
        encrypted_aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    print("Eve: AES key decrypted successfully")
    print(f"AES keys match: {recovered_key == aes_key}")
except ValueError:
    print("Eve: AES key decryption failed")
