"""
Database functions for TaskFlow Pro
JSON database management and operations
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any
from utils.constants import DATE_FORMAT, DATETIME_FORMAT

class Database:
    """Handle all database operations with JSON files"""
    
    def __init__(self, users_path: str, tasks_path: str, history_path: str):
        """
        Initialize database with file paths
        
        Args:
            users_path: Path to users.json
            tasks_path: Path to tasks.json
            history_path: Path to history.json
        """
        self.users_path = users_path
        self.tasks_path = tasks_path
        self.history_path = history_path
        self._ensure_files_exist()
    
    def _ensure_files_exist(self):
        """Create JSON files if they don't exist"""
        files = {
            self.users_path: {"users": []},
            self.tasks_path: {"tasks": []},
            self.history_path: {"history": []}
        }
        
        for file_path, default_content in files.items():
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            if not os.path.exists(file_path):
                with open(file_path, 'w') as f:
                    json.dump(default_content, f, indent=2)
    
    def _read_file(self, file_path: str) -> Dict:
        """Read JSON file"""
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return {}
    
    def _write_file(self, file_path: str, data: Dict):
        """Write JSON file"""
        try:
            with open(file_path, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error writing to {file_path}: {e}")
    
    # User Operations
    def get_user_by_username(self, username: str) -> Optional[Dict]:
        """Get user by username"""
        data = self._read_file(self.users_path)
        for user in data.get("users", []):
            if user.get("username") == username:
                return user
        return None
    
    def get_user_by_email(self, email: str) -> Optional[Dict]:
        """Get user by email"""
        data = self._read_file(self.users_path)
        for user in data.get("users", []):
            if user.get("email") == email:
                return user
        return None
    
    def get_user_by_id(self, user_id: str) -> Optional[Dict]:
        """Get user by ID"""
        data = self._read_file(self.users_path)
        for user in data.get("users", []):
            if user.get("id") == user_id:
                return user
        return None
    
    def add_user(self, user: Dict) -> bool:
        """Add new user"""
        data = self._read_file(self.users_path)
        data["users"].append(user)
        self._write_file(self.users_path, data)
        return True
    
    def update_user(self, user_id: str, user_data: Dict) -> bool:
        """Update user information"""
        data = self._read_file(self.users_path)
        for user in data.get("users", []):
            if user.get("id") == user_id:
                user.update(user_data)
                self._write_file(self.users_path, data)
                return True
        return False
    
    # Task Operations
    def add_task(self, task: Dict) -> bool:
        """Add new task"""
        data = self._read_file(self.tasks_path)
        data["tasks"].append(task)
        self._write_file(self.tasks_path, data)
        return True
    
    def get_tasks_by_user(self, user_id: str) -> List[Dict]:
        """Get all tasks for a user"""
        data = self._read_file(self.tasks_path)
        return [task for task in data.get("tasks", []) if task.get("user_id") == user_id]
    
    def get_task_by_id(self, task_id: str) -> Optional[Dict]:
        """Get task by ID"""
        data = self._read_file(self.tasks_path)
        for task in data.get("tasks", []):
            if task.get("id") == task_id:
                return task
        return None
    
    def update_task(self, task_id: str, task_data: Dict) -> bool:
        """Update task"""
        data = self._read_file(self.tasks_path)
        for task in data.get("tasks", []):
            if task.get("id") == task_id:
                task.update(task_data)
                self._write_file(self.tasks_path, data)
                return True
        return False
    
    def delete_task(self, task_id: str) -> Optional[Dict]:
        """Delete task (move to history)"""
        data = self._read_file(self.tasks_path)
        task = None
        for i, t in enumerate(data.get("tasks", [])):
            if t.get("id") == task_id:
                task = data["tasks"].pop(i)
                break
        
        if task:
            self._write_file(self.tasks_path, data)
        return task
    
    def task_exists(self, user_id: str, title: str) -> bool:
        """Check if task title exists for user"""
        tasks = self.get_tasks_by_user(user_id)
        return any(task.get("title") == title for task in tasks)
    
    # History Operations
    def add_to_history(self, history_item: Dict) -> bool:
        """Add item to history"""
        data = self._read_file(self.history_path)
        data["history"].append(history_item)
        self._write_file(self.history_path, data)
        return True
    
    def get_history_by_user(self, user_id: str) -> List[Dict]:
        """Get history items for a user"""
        data = self._read_file(self.history_path)
        return [item for item in data.get("history", []) if item.get("user_id") == user_id]
    
    def get_history_item_by_id(self, history_id: str) -> Optional[Dict]:
        """Get history item by ID"""
        data = self._read_file(self.history_path)
        for item in data.get("history", []):
            if item.get("id") == history_id:
                return item
        return None
    
    def restore_from_history(self, history_id: str) -> Optional[Dict]:
        """Restore item from history and remove from history"""
        data = self._read_file(self.history_path)
        item = None
        for i, h in enumerate(data.get("history", [])):
            if h.get("id") == history_id:
                item = data["history"].pop(i)
                break
        
        if item:
            self._write_file(self.history_path, data)
        return item
    
    def delete_from_history(self, history_id: str) -> bool:
        """Permanently delete from history"""
        data = self._read_file(self.history_path)
        for i, item in enumerate(data.get("history", [])):
            if item.get("id") == history_id:
                data["history"].pop(i)
                self._write_file(self.history_path, data)
                return True
        return False
