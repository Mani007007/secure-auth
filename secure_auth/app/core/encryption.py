from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

nonce = os.urandom(12)

print(type(nonce))
print(len(nonce))
print(nonce.hex())


key = AESGCM.generate_key(bit_length=256)
print(type(key))
print(len(key))
print(key.hex())
# Initialize AES-GCM
aesgcm = AESGCM(key)
print(aesgcm)
print(type(aesgcm))


def encrypt_data(plaintext: str):
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, plaintext, None)
    return {"nonce": nonce, "ciphertext": ciphertext}


def decrypt_data(encrypted_data: dict):
    nonce = encrypted_data["nonce"]
    ciphertext = encrypted_data["ciphertext"]
    decrypted_bytes = aesgcm.decrypt(nonce, ciphertext, None)
    return decrypted_bytes.decode("utf-8")


encrypted_details = encrypt_data(b"Manikandan Duraisamy")
print(decrypt_data(encrypted_details))
