"""
Constants for TaskFlow Pro
Centralized constants used throughout the application
"""

import os
from datetime import datetime

# Environment Variables
SECRET_KEY = os.getenv("SECRET_KEY", "taskflow-secret-key-change-in-production")

# Date/Time Formats
DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
DISPLAY_DATE_FORMAT = "%b %d, %Y"
DISPLAY_DATETIME_FORMAT = "%b %d, %Y at %I:%M %p"

# Task Constants
TASK_ID_PREFIX = "TASK"
MAX_TITLE_LENGTH = 100
MAX_DESCRIPTION_LENGTH = 500

# User Constants
MIN_USERNAME_LENGTH = 3
MAX_USERNAME_LENGTH = 20
MAX_FULLNAME_LENGTH = 50
MIN_EMAIL_LENGTH = 5
MAX_EMAIL_LENGTH = 100

# Messages
SUCCESS_MESSAGES = {
    "login_success": "✅ Login successful! Redirecting to dashboard...",
    "registration_success": "✅ Registration successful! Please log in.",
    "logout_success": "✅ Logged out successfully!",
    "task_created": "✅ Task created successfully!",
    "task_updated": "✅ Task updated successfully!",
    "task_deleted": "✅ Task moved to history!",
    "task_restored": "✅ Task restored successfully!",
    "task_completed": "✅ Task marked as completed!",
    "profile_updated": "✅ Profile updated successfully!",
    "password_changed": "✅ Password changed successfully!",
}

ERROR_MESSAGES = {
    "invalid_credentials": "❌ Invalid username/email or password!",
    "user_not_found": "❌ User not found!",
    "email_exists": "❌ Email already registered!",
    "username_exists": "❌ Username already taken!",
    "weak_password": "❌ Password does not meet strength requirements!",
    "invalid_email": "❌ Invalid email format!",
    "blank_fields": "❌ All fields are required!",
    "passwords_mismatch": "❌ Passwords do not match!",
    "task_not_found": "❌ Task not found!",
    "duplicate_task": "❌ Task title already exists!",
    "invalid_date": "❌ Invalid date format!",
    "db_error": "❌ Database error occurred!",
}

WARNING_MESSAGES = {
    "confirm_delete": "⚠️ Are you sure? This will move the task to history.",
    "confirm_permanent_delete": "⚠️ PERMANENT DELETE: This action cannot be undone!",
    "unsaved_changes": "⚠️ You have unsaved changes!",
}

INFO_MESSAGES = {
    "no_tasks": "📋 No tasks yet. Create your first task!",
    "no_history": "📜 No deleted tasks in history.",
    "loading": "⏳ Loading...",
}

# Validation Patterns
EMAIL_REGEX = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
USERNAME_REGEX = r'^[a-zA-Z0-9_-]{3,20}$'
PASSWORD_REGEX = r'^(?=.*[A-Z])(?=.*[0-9])(?=.*[!@#$%^&*])[A-Za-z0-9!@#$%^&*]{8,}$'
