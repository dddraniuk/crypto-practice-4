from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature

plaintext = Path("message.txt").read_bytes()
signature = Path("signature.bin").read_bytes()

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
    print("Signature VALID")
except InvalidSignature:
    print("Signature INVALID")
