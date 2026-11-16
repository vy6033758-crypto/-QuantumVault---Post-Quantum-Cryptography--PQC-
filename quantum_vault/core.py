import os
from pqcrypto.kem import ml_kem_768
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes

class QuantumVaultCore:
    @staticmethod
    def generate_keypair():
        """Generates an ML-KEM-768 public and private key pair."""
        public_key, secret_key = ml_kem_768.keygen()
        return public_key, secret_key

    @staticmethod
    def save_keys(public_key: bytes, secret_key: bytes, pub_path: str, sec_path: str):
        """Saves binary key files to disk with strict file permissions (600)."""
        with open(pub_path, "wb") as f:
            f.write(public_key)
        os.chmod(pub_path, 0o644)

        with open(sec_path, "wb") as f:
            f.write(secret_key)
        os.chmod(sec_path, 0o600)  # Restricted access for private key

    @staticmethod
    def load_keys(pub_path: str, sec_path: str):
        """Loads public and private keys from disk."""
        with open(pub_path, "rb") as f:
            public_key = f.read()
        with open(sec_path, "rb") as f:
            secret_key = f.read()
        return public_key, secret_key

    @classmethod
    def encrypt_file(cls, file_path: str, public_key: bytes, output_path: str):
        """
        Encrypts a file using Hybrid ML-KEM-768 + AES-256-GCM.
        Format layout: [2-byte KEM CT Len][KEM Ciphertext][12-byte Nonce][AES Ciphertext + Tag]
        """
        with open(file_path, "rb") as f:
            plaintext = f.read()

        # 1. Encapsulate shared secret using ML-KEM
        kem_ciphertext, shared_secret = ml_kem_768.encaps(public_key)

        # 2. Derive symmetric key via HKDF-SHA256
        hkdf = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"QuantumVault-FileEncryption-V1",
        )
        aes_key = hkdf.derive(shared_secret)

        # 3. Encrypt payload with AES-256-GCM
        aesgcm = AESGCM(aes_key)
        nonce = os.urandom(12)
        aes_ciphertext = aesgcm.encrypt(nonce, plaintext, associated_data=None)

        # 4. Write container bundle
        kem_ct_len = len(kem_ciphertext)
        with open(output_path, "wb") as f:
            f.write(kem_ct_len.to_bytes(2, byteorder="big"))
            f.write(kem_ciphertext)
            f.write(nonce)
            f.write(aes_ciphertext)

    @classmethod
    def decrypt_file(cls, encrypted_path: str, secret_key: bytes, output_path: str):
        """Decrypts a QuantumVault container file back to plaintext."""
        with open(encrypted_path, "rb") as f:
            data = f.read()

        # Parse components
        kem_ct_len = int.from_bytes(data[:2], byteorder="big")
        offset = 2

        kem_ciphertext = data[offset : offset + kem_ct_len]
        offset += kem_ct_len

        nonce = data[offset : offset + 12]
        offset += 12

        aes_ciphertext = data[offset:]

        # 1. Decapsulate shared secret using ML-KEM secret key
        shared_secret = ml_kem_768.decaps(secret_key, kem_ciphertext)

        # 2. Derive symmetric key via HKDF-SHA256
        hkdf = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"QuantumVault-FileEncryption-V1",
        )
        aes_key = hkdf.derive(shared_secret)

        # 3. Authenticate and decrypt payload
        aesgcm = AESGCM(aes_key)
        plaintext = aesgcm.decrypt(nonce, aes_ciphertext, associated_data=None)

        with open(output_path, "wb") as f:
            f.write(plaintext)