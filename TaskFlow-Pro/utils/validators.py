"""
Validators for TaskFlow Pro
Data validation functions for user inputs
"""

import re
from typing import Tuple
from utils.constants import (
    EMAIL_REGEX, USERNAME_REGEX, PASSWORD_REGEX,
    MIN_PASSWORD_LENGTH, MIN_USERNAME_LENGTH, MAX_USERNAME_LENGTH,
    MIN_EMAIL_LENGTH, MAX_EMAIL_LENGTH, MAX_FULLNAME_LENGTH,
    MAX_TITLE_LENGTH, MAX_DESCRIPTION_LENGTH
)

def validate_email(email: str) -> Tuple[bool, str]:
    """
    Validate email format
    
    Args:
        email: Email to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not email:
        return False, "Email is required"
    
    if len(email) < MIN_EMAIL_LENGTH or len(email) > MAX_EMAIL_LENGTH:
        return False, f"Email must be between {MIN_EMAIL_LENGTH} and {MAX_EMAIL_LENGTH} characters"
    
    if not re.match(EMAIL_REGEX, email):
        return False, "Invalid email format"
    
    return True, ""

def validate_password(password: str) -> Tuple[bool, str]:
    """
    Validate password strength
    
    Args:
        password: Password to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not password:
        return False, "Password is required"
    
    if len(password) < MIN_PASSWORD_LENGTH:
        return False, f"Password must be at least {MIN_PASSWORD_LENGTH} characters"
    
    if not re.match(PASSWORD_REGEX, password):
        return False, "Password must contain uppercase, number, and special character (!@#$%^&*)"
    
    return True, ""

def validate_username(username: str) -> Tuple[bool, str]:
    """
    Validate username format
    
    Args:
        username: Username to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not username:
        return False, "Username is required"
    
    if len(username) < MIN_USERNAME_LENGTH or len(username) > MAX_USERNAME_LENGTH:
        return False, f"Username must be between {MIN_USERNAME_LENGTH} and {MAX_USERNAME_LENGTH} characters"
    
    if not re.match(USERNAME_REGEX, username):
        return False, "Username can only contain letters, numbers, underscores, and hyphens"
    
    return True, ""

def validate_full_name(full_name: str) -> Tuple[bool, str]:
    """
    Validate full name
    
    Args:
        full_name: Full name to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not full_name:
        return False, "Full name is required"
    
    if len(full_name) > MAX_FULLNAME_LENGTH:
        return False, f"Full name must not exceed {MAX_FULLNAME_LENGTH} characters"
    
    if not full_name.replace(" ", "").replace("-", "").isalpha():
        return False, "Full name can only contain letters, spaces, and hyphens"
    
    return True, ""

def validate_task_title(title: str) -> Tuple[bool, str]:
    """
    Validate task title
    
    Args:
        title: Task title to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not title:
        return False, "Task title is required"
    
    if len(title) > MAX_TITLE_LENGTH:
        return False, f"Task title must not exceed {MAX_TITLE_LENGTH} characters"
    
    return True, ""

def validate_task_description(description: str) -> Tuple[bool, str]:
    """
    Validate task description
    
    Args:
        description: Task description to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if len(description) > MAX_DESCRIPTION_LENGTH:
        return False, f"Description must not exceed {MAX_DESCRIPTION_LENGTH} characters"
    
    return True, ""

def validate_task_data(title: str, description: str, category: str, priority: str, due_date: str) -> Tuple[bool, str]:
    """
    Validate complete task data
    
    Args:
        title: Task title
        description: Task description
        category: Task category
        priority: Task priority
        due_date: Task due date
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    valid, msg = validate_task_title(title)
    if not valid:
        return False, msg
    
    valid, msg = validate_task_description(description)
    if not valid:
        return False, msg
    
    if not category:
        return False, "Category is required"
    
    if not priority:
        return False, "Priority is required"
    
    if not due_date:
        return False, "Due date is required"
    
    return True, ""

def validate_passwords_match(password: str, confirm_password: str) -> Tuple[bool, str]:
    """
    Validate that passwords match
    
    Args:
        password: Password
        confirm_password: Confirmation password
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if password != confirm_password:
        return False, "Passwords do not match"
    
    return True, ""

