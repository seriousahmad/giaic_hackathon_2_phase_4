import bcrypt
from typing import Union
from app.utils.security import validate_password_strength


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt
    """
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt(rounds=12)
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
    return hashed_password.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password
    """
    plain_pwd_bytes = plain_password.encode('utf-8')
    hashed_pwd_bytes = hashed_password.encode('utf-8')

    return bcrypt.checkpw(plain_pwd_bytes, hashed_pwd_bytes)


def validate_and_hash_password(password: str) -> str:
    """
    Validate password strength and hash it if valid
    """
    # Validate password strength
    is_valid, message = validate_password_strength(password)
    if not is_valid:
        raise ValueError(message)

    # Hash the password
    return hash_password(password)