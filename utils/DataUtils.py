import base64
import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# Use a fixed salt for consistency, but in production use a random salt stored securely
SALT = b'static_salt_for_demo'
KEY = None

def _get_key():
    global KEY
    if KEY is None:
        # In production, get password from environment variable
        password = os.environ.get('ENCRYPTION_KEY', 'default_demo_key_change_in_production')
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=SALT,
            iterations=100000,
        )
        KEY = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    return KEY

def encode(plain_text: str) -> str:
    """Encrypt plain text using Fernet symmetric encryption."""
    f = Fernet(_get_key())
    encrypted = f.encrypt(plain_text.encode())
    return encrypted.decode()

def decode(encoded_text: str) -> str:
    """Decrypt encoded text using Fernet symmetric encryption."""
    f = Fernet(_get_key())
    decrypted = f.decrypt(encoded_text.encode())
    return decrypted.decode()