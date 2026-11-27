from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

keys_dir = Path("keys")
keys_dir.mkdir(exist_ok=True)

def generate_rsa_keys(name):
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    public_key = private_key.public_key()

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    (keys_dir / f"{name}_private.pem").write_bytes(private_pem)
    (keys_dir / f"{name}_public.pem").write_bytes(public_pem)

    print(f"{name}: RSA keys generated successfully")


generate_rsa_keys("alice")
generate_rsa_keys("bob")
