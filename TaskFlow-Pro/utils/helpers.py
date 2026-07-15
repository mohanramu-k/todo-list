"""
Helper functions for TaskFlow Pro
Utility functions used throughout the application
"""

import uuid
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from utils.constants import DATE_FORMAT, DATETIME_FORMAT, DISPLAY_DATE_FORMAT, TASK_ID_PREFIX

def generate_user_id() -> str:
    """Generate unique user ID"""
    return str(uuid.uuid4())

def generate_task_id() -> str:
    """Generate unique task ID"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_suffix = str(uuid.uuid4())[:8].upper()
    return f"{TASK_ID_PREFIX}-{timestamp}-{random_suffix}"

def generate_history_id() -> str:
    """Generate unique history ID"""
    return str(uuid.uuid4())

def get_current_datetime() -> str:
    """Get current datetime as string"""
    return datetime.now().strftime(DATETIME_FORMAT)

def get_current_date() -> str:
    """Get current date as string"""
    return datetime.now().strftime(DATE_FORMAT)

def format_datetime(dt_string: str) -> str:
    """Format datetime for display"""
    try:
        dt = datetime.strptime(dt_string, DATETIME_FORMAT)
        return dt.strftime(DISPLAY_DATE_FORMAT)
    except:
        return dt_string

def parse_date(date_string: str) -> Optional[datetime]:
    """Parse date string to datetime object"""
    try:
        return datetime.strptime(date_string, DATE_FORMAT)
    except:
        return None

def is_date_today(date_string: str) -> bool:
    """Check if date is today"""
    try:
        date = datetime.strptime(date_string, DATE_FORMAT).date()
        return date == datetime.now().date()
    except:
        return False

def is_date_overdue(date_string: str) -> bool:
    """Check if date is overdue"""
    try:
        date = datetime.strptime(date_string, DATE_FORMAT).date()
        return date < datetime.now().date()
    except:
        return False

def is_date_upcoming(date_string: str, days: int = 7) -> bool:
    """Check if date is upcoming within specified days"""
    try:
        date = datetime.strptime(date_string, DATE_FORMAT).date()
        today = datetime.now().date()
        upcoming = today + timedelta(days=days)
        return today <= date <= upcoming
    except:
        return False

def calculate_completion_percentage(total: int, completed: int) -> float:
    """Calculate completion percentage"""
    if total == 0:
        return 0.0
    return round((completed / total) * 100, 2)

def sort_tasks(tasks: List[Dict], sort_by: str = "created_at", reverse: bool = False) -> List[Dict]:
    """
    Sort tasks by specified field
    
    Args:
        tasks: List of tasks to sort
        sort_by: Field to sort by (created_at, title, priority, due_date, status)
        reverse: Sort in reverse order
        
    Returns:
        Sorted list of tasks
    """
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    status_order = {"Pending": 1, "Completed": 2}
    
    if sort_by == "priority":
        return sorted(tasks, key=lambda x: priority_order.get(x.get("priority", "Low"), 3), reverse=reverse)
    elif sort_by == "status":
        return sorted(tasks, key=lambda x: status_order.get(x.get("status", "Pending"), 1), reverse=reverse)
    else:
        return sorted(tasks, key=lambda x: x.get(sort_by, ""), reverse=reverse)

def filter_tasks(tasks: List[Dict], category: Optional[str] = None, 
                priority: Optional[str] = None, status: Optional[str] = None) -> List[Dict]:
    """
    Filter tasks by criteria
    
    Args:
        tasks: List of tasks to filter
        category: Filter by category
        priority: Filter by priority
        status: Filter by status
        
    Returns:
        Filtered list of tasks
    """
    filtered = tasks
    
    if category and category != "All":
        filtered = [t for t in filtered if t.get("category") == category]
    
    if priority and priority != "All":
        filtered = [t for t in filtered if t.get("priority") == priority]
    
    if status and status != "All":
        filtered = [t for t in filtered if t.get("status") == status]
    
    return filtered

def search_tasks(tasks: List[Dict], query: str) -> List[Dict]:
    """
    Search tasks by title or description
    
    Args:
        tasks: List of tasks to search
        query: Search query
        
    Returns:
        List of matching tasks
    """
    query = query.lower()
    return [
        t for t in tasks 
        if query in t.get("title", "").lower() or query in t.get("description", "").lower()
    ]

def paginate_items(items: List[Dict], page: int = 1, items_per_page: int = 10) -> tuple:
    """
    Paginate items
    
    Args:
        items: List of items to paginate
        page: Page number (1-indexed)
        items_per_page: Items per page
        
    Returns:
        Tuple of (paginated_items, total_pages, start_idx, end_idx)
    """
    total_items = len(items)
    total_pages = max(1, (total_items + items_per_page - 1) // items_per_page)
    page = max(1, min(page, total_pages))
    
    start_idx = (page - 1) * items_per_page
    end_idx = start_idx + items_per_page
    
    paginated = items[start_idx:end_idx]
    
    return paginated, total_pages, start_idx, end_idx

def get_task_statistics(tasks: List[Dict]) -> Dict:
    """
    Calculate task statistics
    
    Args:
        tasks: List of tasks
        
    Returns:
        Dictionary with statistics
    """
    total = len(tasks)
    completed = len([t for t in tasks if t.get("status") == "Completed"])
    pending = len([t for t in tasks if t.get("status") == "Pending"])
    high_priority = len([t for t in tasks if t.get("priority") == "High"])
    today_tasks = len([t for t in tasks if is_date_today(t.get("due_date", ""))])
    
    completion_pct = calculate_completion_percentage(total, completed)
    
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "high_priority": high_priority,
        "today": today_tasks,
        "completion_percentage": completion_pct
    }
