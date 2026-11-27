from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

aes_key = Path("keys/aes_key.bin").read_bytes()
ciphertext = Path("message.enc").read_bytes()

nonce = bytes.fromhex("981b56d4d548152ffd14da3c")

data = bytearray(ciphertext)
data[10] ^= 1

modified_ciphertext = bytes(data)
Path("message_modified.enc").write_bytes(modified_ciphertext)

print("One byte in the encrypted message was modified")

aes = AESGCM(aes_key)

try:
    decrypted = aes.decrypt(nonce, modified_ciphertext, None)
    print("Message decrypted successfully")
except InvalidTag:
    print("Decryption failed: authentication check failed")
