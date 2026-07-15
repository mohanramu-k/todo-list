"""
Authentication functions for TaskFlow Pro
User registration and login
"""

import uuid
from datetime import datetime
from typing import Tuple, Optional, Dict
from utils.security import hash_password, verify_password
from utils.database import Database
from utils.validators import (
    validate_email, validate_password, validate_username,
    validate_full_name, validate_passwords_match
)
from utils.constants import DATETIME_FORMAT

class Auth:
    """Handle authentication operations"""
    
    def __init__(self, db: Database):
        """
        Initialize Auth with database
        
        Args:
            db: Database instance
        """
        self.db = db
    
    def register_user(self, full_name: str, username: str, email: str, 
                     password: str, confirm_password: str) -> Tuple[bool, str]:
        """
        Register a new user
        
        Args:
            full_name: User's full name
            username: User's username
            email: User's email
            password: User's password
            confirm_password: Password confirmation
            
        Returns:
            Tuple of (success, message)
        """
        # Validate full name
        valid, msg = validate_full_name(full_name)
        if not valid:
            return False, msg
        
        # Validate username
        valid, msg = validate_username(username)
        if not valid:
            return False, msg
        
        # Validate email
        valid, msg = validate_email(email)
        if not valid:
            return False, msg
        
        # Validate password
        valid, msg = validate_password(password)
        if not valid:
            return False, msg
        
        # Validate passwords match
        valid, msg = validate_passwords_match(password, confirm_password)
        if not valid:
            return False, msg
        
        # Check if username exists
        if self.db.get_user_by_username(username):
            return False, "Username already taken!"
        
        # Check if email exists
        if self.db.get_user_by_email(email):
            return False, "Email already registered!"
        
        # Create user
        user = {
            "id": str(uuid.uuid4()),
            "full_name": full_name,
            "username": username,
            "email": email,
            "password": hash_password(password),
            "created_at": datetime.now().strftime(DATETIME_FORMAT),
            "updated_at": datetime.now().strftime(DATETIME_FORMAT),
            "theme": "dark",
            "bio": "",
            "avatar": ""
        }
        
        self.db.add_user(user)
        return True, "Registration successful!"
    
    def login_user(self, username_or_email: str, password: str) -> Tuple[bool, str, Optional[Dict]]:
        """
        Login a user
        
        Args:
            username_or_email: Username or email
            password: User's password
            
        Returns:
            Tuple of (success, message, user_data)
        """
        if not username_or_email or not password:
            return False, "Username/Email and password required!", None
        
        # Try to find user by username or email
        user = self.db.get_user_by_username(username_or_email)
        if not user:
            user = self.db.get_user_by_email(username_or_email)
        
        if not user:
            return False, "Invalid username/email or password!", None
        
        # Verify password
        if not verify_password(password, user.get("password", "")):
            return False, "Invalid username/email or password!", None
        
        return True, "Login successful!", user
    
    def verify_user_exists(self, user_id: str) -> bool:
        """Verify user exists"""
        return self.db.get_user_by_id(user_id) is not None
