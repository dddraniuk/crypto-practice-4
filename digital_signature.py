from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

plaintext = Path("message.txt").read_bytes()

alice_private_key = serialization.load_pem_private_key(
    Path("keys/alice_private.pem").read_bytes(),
    password=None
)

signature = alice_private_key.sign(
    plaintext,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

Path("signature.bin").write_bytes(signature)

print("Digital signature created successfully")
print(f"Signature size: {len(signature)} bytes")

alice_public_key = serialization.load_pem_public_key(
    Path("keys/alice_public.pem").read_bytes()
)

try:
    alice_public_key.verify(
        signature,
        plaintext,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("Signature verification successful")
except Exception:
    print("Signature verification failed")
