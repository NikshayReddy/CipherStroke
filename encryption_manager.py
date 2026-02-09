from cryptography.fernet import Fernet
import os

class EncryptionManager:
    def __init__(self, key_file="key.key"):
        self.key_file = key_file
        self.key = self.load_or_create_key()
        self.cipher = Fernet(self.key)

    def load_or_create_key(self):
        """Loads an existing key or creates a new one if missing."""
        if os.path.exists(self.key_file):
            with open(self.key_file, "rb") as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_file, "wb") as f:
                f.write(key)
            return key

    def encrypt_data(self, data):
        """Encrypts string data."""
        if isinstance(data, str):
            data = data.encode()
        return self.cipher.encrypt(data)

    def decrypt_data(self, encrypted_data):
        """Decrypts bytes data."""
        try:
            return self.cipher.decrypt(encrypted_data).decode()
        except Exception as e:
            return f"[Decryption Error: {str(e)}]"
