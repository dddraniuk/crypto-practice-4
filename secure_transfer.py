from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

keys_dir = Path("keys")

aes_key = (keys_dir / "aes_key.bin").read_bytes()

bob_public_key = serialization.load_pem_public_key(
    (keys_dir / "bob_public.pem").read_bytes()
)

encrypted_aes_key = bob_public_key.encrypt(
    aes_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

Path("encrypted_aes_key.bin").write_bytes(encrypted_aes_key)

print("AES key encrypted with Bob's public key")

bob_private_key = serialization.load_pem_private_key(
    (keys_dir / "bob_private.pem").read_bytes(),
    password=None
)

recovered_aes_key = bob_private_key.decrypt(
    encrypted_aes_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("AES key decrypted successfully")
print(f"AES keys match: {aes_key == recovered_aes_key}")

nonce = bytes.fromhex("981b56d4d548152ffd14da3c")
ciphertext = Path("message.enc").read_bytes()

aes = AESGCM(recovered_aes_key)
plaintext = aes.decrypt(nonce, ciphertext, None)

Path("message_decrypted.txt").write_bytes(plaintext)

original_message = Path("message.txt").read_bytes()

print(f"Messages match: {original_message == plaintext}")
print("Message decrypted successfully")
