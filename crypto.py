import os
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

class CryptoManager:
    """
    Handles AES-GCM encryption/decryption for AliasVault using PBKDF2 key derivation.
    """
    ITERATIONS = 100_000
    SALT_SIZE = 16
    KEY_SIZE = 32

    @staticmethod
    def _derive_key(password: str, salt: bytes) -> bytes:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=CryptoManager.KEY_SIZE,
            salt=salt,
            iterations=CryptoManager.ITERATIONS,
            backend=default_backend()
        )
        return kdf.derive(password.encode())

    @classmethod
    def encrypt(cls, data: str, password: str) -> bytes:
        salt = os.urandom(cls.SALT_SIZE)
        key = cls._derive_key(password, salt)
        aesgcm = AESGCM(key)
        nonce = os.urandom(12)
        ciphertext = aesgcm.encrypt(nonce, data.encode(), None)
        return salt + nonce + ciphertext

    @classmethod
    def decrypt(cls, encrypted_data: bytes, password: str) -> str:
        try:
            salt = encrypted_data[:cls.SALT_SIZE]
            nonce = encrypted_data[cls.SALT_SIZE:cls.SALT_SIZE + 12]
            ciphertext = encrypted_data[cls.SALT_SIZE + 12:]
            
            key = cls._derive_key(password, salt)
            aesgcm = AESGCM(key)
            decrypted_data = aesgcm.decrypt(nonce, ciphertext, None)
            return decrypted_data.decode()
        except Exception:
            raise ValueError("Decryption failed. Invalid password or corrupted vault.")

    @staticmethod
    def hash_password(password: str) -> str:
        """Creates a verification hash to validate password correctness."""
        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def verify_password(password: str, stored_hash: str) -> bool:
        return hashlib.sha256(password.encode()).hexdigest() == stored_hash