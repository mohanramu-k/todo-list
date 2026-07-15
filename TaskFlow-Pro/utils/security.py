"""
Security utilities for TaskFlow Pro
Password hashing and security functions
"""

import bcrypt
import hashlib
import secrets
from typing import Tuple

def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt
    
    Args:
        password: Plain text password
        
    Returns:
        Hashed password string
    """
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password: str, hashed: str) -> bool:
    """
    Verify a password against its hash
    
    Args:
        password: Plain text password to verify
        hashed: Hashed password to check against
        
    Returns:
        True if password matches, False otherwise
    """
    try:
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    except Exception:
        return False

def generate_secure_token(length: int = 32) -> str:
    """
    Generate a secure random token
    
    Args:
        length: Length of token to generate
        
    Returns:
        Secure random token string
    """
    return secrets.token_hex(length // 2)

def sanitize_input(user_input: str) -> str:
    """
    Basic sanitization for user input
    
    Args:
        user_input: Raw user input
        
    Returns:
        Sanitized input string
    """
    if not isinstance(user_input, str):
        return ""
    return user_input.strip()

def is_safe_filename(filename: str) -> bool:
    """
    Check if filename is safe
    
    Args:
        filename: Filename to check
        
    Returns:
        True if safe, False otherwise
    """
    dangerous_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']
    return not any(char in filename for char in dangerous_chars)
