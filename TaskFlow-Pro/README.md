# TaskFlow Pro - Production-Ready Task Management System

A complete, professional Streamlit application for personal task management with authentication, analytics, and a beautiful modern UI.

![TaskFlow Pro](https://img.shields.io/badge/TaskFlow%20Pro-v1.0.0-blue?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.12%2B-blue?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.1-red?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🌟 Features

### ✨ Core Features
- ✅ **User Authentication** - Secure registration and login with bcrypt password hashing
- ✅ **Dashboard** - Beautiful analytics dashboard with task statistics and overview
- ✅ **Task Management** - Complete CRUD operations (Create, Read, Update, Delete)
- ✅ **Smart Filtering** - Filter by category, priority, and status
- ✅ **Search Functionality** - Search tasks by title or description
- ✅ **Recycle Bin** - Soft delete with restore capability
- ✅ **User Profile** - Manage personal information and preferences
- ✅ **Settings Page** - Appearance, notifications, and app information
- ✅ **Dark/Light Theme** - Professional theme support
- ✅ **Responsive Design** - Works on desktop and mobile

### 🎯 Task Management
- Create tasks with title, description, category, priority, and due date
- Mark tasks as complete or pending
- Edit existing tasks
- Search and filter tasks
- Sort by various criteria
- Move tasks to recycle bin
- Restore or permanently delete tasks

### 📊 Analytics
- Total tasks count
- Completion statistics
- Pending tasks tracking
- High priority alerts
- Today's tasks overview
- Completion percentage
- Task priority distribution
- Task status breakdown

---

## 📋 Project Structure

```
TaskFlow-Pro/
│
├── app.py                          # Main application entry point
├── requirements.txt                # Python dependencies
├── runtime.txt                     # Python version for deployment
├── render.yaml                     # Render deployment configuration
├── README.md                       # Project documentation
├── .env                            # Environment variables
├── .env.example                    # Example environment file
│
├── assets/                         # Static assets
│   ├── logo.png
│   ├── background.jpg
│   └── avatar.png
│
├── database/                       # JSON Database files
│   ├── users.json                  # User accounts and credentials
│   ├── tasks.json                  # Active tasks
│   └── history.json                # Deleted tasks (recycle bin)
│
├── pages/                          # Page modules
│   ├── Login.py                    # Login page
│   ├── Register.py                 # Registration page
│   ├── Dashboard.py                # Analytics dashboard
│   ├── Todo.py                     # Task management interface
│   ├── History.py                  # Recycle bin
│   ├── Profile.py                  # User profile
│   └── Settings.py                 # Application settings
│
├── components/                     # Reusable UI components
│   ├── navbar.py                   # Top navigation
│   ├── sidebar.py                  # Side navigation
│   ├── cards.py                    # Card components
│   ├── widgets.py                  # Common widgets
│   └── footer.py                   # Footer component
│
├── utils/                          # Utility modules
│   ├── auth.py                     # Authentication logic
│   ├── database.py                 # Database operations
│   ├── security.py                 # Security functions (bcrypt)
│   ├── validators.py               # Input validation
│   ├── helpers.py                  # Helper functions
│   └── constants.py                # Application constants
│
└── config/
    └── config.py                   # Central configuration
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.12 or higher
- pip (Python package manager)
- Git (optional)

### Installation

1. **Clone or download the project**
```bash
# If using git
git clone https://github.com/yourusername/TaskFlow-Pro.git
cd TaskFlow-Pro

# Or manually download and extract
```

2. **Create virtual environment** (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
streamlit run app.py
```

5. **Open in browser**
```
http://localhost:8501
```

---

## 📝 Demo Credentials

Test the application with demo account:

- **Username:** `demo`
- **Password:** `Demo@123`

---

## 🔐 Authentication

### Registration
- Full Name
- Username (3-20 characters, alphanumeric + underscore/hyphen)
- Email (valid format)
- Password with strength requirements:
  - Minimum 8 characters
  - At least one uppercase letter
  - At least one number
  - At least one special character (!@#$%^&*)

### Login
- Login with username or email
- Secure password verification using bcrypt
- Session management with Streamlit session state

---

## 📊 Database Structure

### users.json
```json
{
  "users": [
    {
      "id": "uuid",
      "full_name": "John Doe",
      "username": "johndoe",
      "email": "john@example.com",
      "password": "hashed_password",
      "theme": "dark",
      "bio": "User biography",
      "avatar": "avatar_url",
      "created_at": "2024-01-01 12:00:00",
      "updated_at": "2024-01-01 12:00:00"
    }
  ]
}
```

### tasks.json
```json
{
  "tasks": [
    {
      "id": "TASK-20240101120000-XXXXXXXX",
      "user_id": "uuid",
      "title": "Task Title",
      "description": "Task Description",
      "category": "Work",
      "priority": "High",
      "due_date": "2024-01-15",
      "status": "Pending",
      "created_at": "2024-01-01 12:00:00",
      "updated_at": "2024-01-01 12:00:00"
    }
  ]
}
```

### history.json
```json
{
  "history": [
    {
      "id": "uuid",
      "user_id": "uuid",
      "title": "Deleted Task",
      "description": "Task Description",
      "category": "Work",
      "priority": "Medium",
      "due_date": "2024-01-15",
      "status": "Pending",
      "created_at": "2024-01-01 12:00:00",
      "deleted_at": "2024-01-05 12:00:00",
      "deleted_by": "username"
    }
  ]
}
```

---

## 🎨 Technology Stack

- **Frontend:** Streamlit
- **Backend:** Python 3.12+
- **Database:** JSON (File-based)
- **Authentication:** bcrypt
- **Data Processing:** pandas
- **Visualization:** plotly
- **UI Components:** streamlit-option-menu, streamlit-extras
- **Image Processing:** Pillow
- **Environment:** python-dotenv

---

## 🔒 Security Features

- ✅ Password hashing with bcrypt (12 rounds)
- ✅ Input validation for all user inputs
- ✅ SQL injection prevention (JSON database)
- ✅ Secure session management
- ✅ Email validation
- ✅ Username uniqueness check
- ✅ Protected routes (authentication required)
- ✅ Logout session cleanup

---

## 🌐 Deployment on Render

### Step 1: Prepare repository
```bash
# Ensure all files are in git
git add .
git commit -m "Initial TaskFlow Pro deployment"
git push origin main
```

### Step 2: Create Render service
1. Go to https://render.com
2. Sign up or log in
3. Click "New Web Service"
4. Connect your GitHub repository
5. Select the TaskFlow-Pro repository

### Step 3: Configure deployment
- **Name:** taskflow-pro
- **Environment:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py`
- **Plan:** Free (or paid for production)

### Step 4: Environment variables
Add in Render dashboard:
```
SECRET_KEY=your-secret-key-here
```

### Step 5: Configure Streamlit
Create `~/.streamlit/config.toml`:
```toml
[server]
headless = true
port = ${PORT}
enableCORS = false

[theme]
primaryColor = "#6366f1"
backgroundColor = "#0f172a"
secondaryBackgroundColor = "#1e293b"
textColor = "#f1f5f9"
font = "sans serif"
```

### Step 6: Deploy
Render will automatically deploy when you push to main branch!

---

## 🛠️ Configuration

### Edit config.py
Customize application settings:

```python
APP_NAME = "TaskFlow Pro"
APP_VERSION = "1.0.0"
PRIMARY_COLOR = "#6366f1"
ITEMS_PER_PAGE = 10
DEFAULT_THEME = "dark"
```

### Environment Variables
Edit `.env` file:
```
SECRET_KEY=your-secret-key
ENV=development
DEBUG=true
```

---

## 📸 Screenshots

*[Placeholder for screenshots]*

- Login Screen
- Registration Screen
- Dashboard
- Task Management
- History Page
- Profile Page
- Settings Page

---

## 🧪 Testing

### Manual Testing Checklist

#### Authentication
- [ ] Register new user
- [ ] Login with credentials
- [ ] Login with email instead of username
- [ ] Logout functionality
- [ ] Password hashing verification

#### Task Management
- [ ] Create new task
- [ ] Edit existing task
- [ ] Mark task complete
- [ ] Delete task to history
- [ ] Search tasks
- [ ] Filter by category
- [ ] Filter by priority
- [ ] Filter by status
- [ ] Pagination works correctly

#### History/Recycle Bin
- [ ] View deleted tasks
- [ ] Restore tasks
- [ ] Permanently delete tasks
- [ ] Search history
- [ ] Filter history

#### Profile
- [ ] Update profile information
- [ ] Change password
- [ ] View statistics
- [ ] Toggle theme

---

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution:** Install requirements
```bash
pip install -r requirements.txt
```

### Issue: "Port 8501 already in use"
**Solution:** Use different port
```bash
streamlit run app.py --server.port 8502
```

### Issue: "Database not found"
**Solution:** Files are created automatically on first run. Check `database/` folder.

### Issue: "Can't connect to Render deployment"
**Solution:** Check environment variables and build logs in Render dashboard.

---

## 📚 Usage Guide

### Create Task
1. Navigate to "Tasks" page
2. Click "Create Task" tab
3. Fill in task details
4. Select category, priority, and due date
5. Click "Create Task"

### Filter Tasks
1. Go to "Search & Filter" tab
2. Enter search query (optional)
3. Select category, priority, or status
4. Results update automatically

### Manage Profile
1. Click "Profile" in sidebar
2. Update personal information
3. Change password
4. View task statistics

### Delete and Restore
1. Tasks page: Click delete button (🗑️)
2. Task moves to History
3. History page: Click restore (♻️) or permanent delete (✕)

---

## 🚀 Future Enhancements

- [ ] Task due date notifications
- [ ] Email notifications
- [ ] Mobile app
- [ ] Real-time collaboration
- [ ] Task templates
- [ ] Recurring tasks
- [ ] Task comments
- [ ] File attachments
- [ ] Advanced analytics
- [ ] Export to CSV/PDF
- [ ] Integration with calendar apps
- [ ] Dark mode sync with system
- [ ] Multi-language support
- [ ] API endpoints
- [ ] Database migration to PostgreSQL

---

## 📄 License

This project is licensed under the MIT License. See LICENSE file for details.

---

## 👥 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📞 Support

For support, email support@taskflow.app or create an issue on GitHub.

---

## 🎓 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [Python Best Practices](https://pep8.org/)
- [Bcrypt Documentation](https://github.com/pyca/bcrypt)
- [JSON Database Design](https://www.json.org/)

---

## 👨‍💻 Developer

**TaskFlow Development Team**

---

## 🙏 Acknowledgments

- Streamlit community
- Python community
- All contributors

---

## 📝 Changelog

### Version 1.0.0 (Initial Release)
- Complete user authentication system
- Full CRUD task management
- Recycle bin functionality
- Analytics dashboard
- User profile management
- Settings page
- Dark/Light theme support
- Render deployment ready

---

**Made with ❤️ for Productivity**

Last Updated: January 2024
