import bcrypt
from cryptography.fernet import Fernet, InvalidToken

from app.config import settings


fernet = Fernet(settings.fernet_key.encode("utf-8"))


def hash_password(plain_password: str) -> str:
    password_bytes = plain_password.encode("utf-8")

    salt = bcrypt.gensalt(
        rounds=settings.bcrypt_rounds
    )

    hashed_password = bcrypt.hashpw(
        password_bytes,
        salt
    )

    return hashed_password.decode("utf-8")


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    password_bytes = plain_password.encode("utf-8")

    hashed_password_bytes = hashed_password.encode("utf-8")

    return bcrypt.checkpw(
        password_bytes,
        hashed_password_bytes
    )


def encrypt_text(plain_text: str) -> str:
    encrypted_bytes = fernet.encrypt(
        plain_text.encode("utf-8")
    )

    return encrypted_bytes.decode("utf-8")


def decrypt_text(encrypted_text: str) -> str:
    try:
        decrypted_bytes = fernet.decrypt(
            encrypted_text.encode("utf-8")
        )

        return decrypted_bytes.decode("utf-8")

    except InvalidToken:
        raise ValueError("Invalid encrypted text or wrong Fernet key.")