"""
Application Configuration
Central configuration for TaskFlow Pro
"""

class Config:
    """Application configuration settings"""
    
    # Application Details
    APP_NAME = "TaskFlow Pro"
    APP_VERSION = "1.0.0"
    DEVELOPER_NAME = "TaskFlow Development Team"
    
    # Page Configuration
    PAGE_TITLE = "TaskFlow Pro - Task Management"
    PAGE_ICON = "✓"
    PAGE_LAYOUT = "wide"
    
    # Database Paths
    USERS_DB_PATH = "database/users.json"
    TASKS_DB_PATH = "database/tasks.json"
    HISTORY_DB_PATH = "database/history.json"
    
    # Theme Settings
    PRIMARY_COLOR = "#6366f1"
    SECONDARY_COLOR = "#8b5cf6"
    SUCCESS_COLOR = "#10b981"
    ERROR_COLOR = "#ef4444"
    WARNING_COLOR = "#f59e0b"
    INFO_COLOR = "#3b82f6"
    
    # Dark Mode
    DARK_MODE_BG = "#0f172a"
    DARK_MODE_SECONDARY = "#1e293b"
    LIGHT_MODE_BG = "#f8fafc"
    LIGHT_MODE_SECONDARY = "#f1f5f9"
    
    # Pagination
    ITEMS_PER_PAGE = 10
    
    # Session Keys
    SESSION_USER_ID = "user_id"
    SESSION_USERNAME = "username"
    SESSION_EMAIL = "email"
    SESSION_THEME = "theme"
    SESSION_LOGGED_IN = "logged_in"
    
    # Password Requirements
    MIN_PASSWORD_LENGTH = 8
    REQUIRE_UPPERCASE = True
    REQUIRE_NUMBERS = True
    REQUIRE_SPECIAL_CHARS = True
    
    # Task Categories
    TASK_CATEGORIES = [
        "Work",
        "Personal",
        "Shopping",
        "Health",
        "Finance",
        "Education",
        "Other"
    ]
    
    # Task Priorities
    TASK_PRIORITIES = ["Low", "Medium", "High"]
    
    # Task Status
    TASK_STATUS = ["Pending", "Completed"]
    
    # Default Settings
    DEFAULT_THEME = "dark"
    DEFAULT_LANGUAGE = "en"
    ITEMS_PER_PAGE = 10
    
    # Toast Messages Duration
    TOAST_DURATION = 3000
