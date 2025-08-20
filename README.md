# Task Manager - Personal Task Manager
**Task Manager** is a personal task manager with a web interface built on Flask, featuring English and Russian localization. The project showcases a production-style CRUD app: modular architecture, internationalization, error handling, and a straightforward deploy setup.

<img width="1433" height="766" alt="task" src="https://github.com/user-attachments/assets/e89d6484-4591-448b-9994-f3f32d72b83b" />

This repository can serve as a starting point for learning projects, pet tools, or small internal apps: clear structure, SQLite by default, flexible configuration, and a bilingual UI.

**Features**
- Tasks: create, edit, complete, and delete
- Priorities: High / Medium / Low
- Statuses: Pending / In Progress / Done
- Due dates with overdue highlighting
- Modern, responsive UI (Bootstrap 5)
- Internationalization (EN/RU, EN by default)
- Storage: SQLite with a single DB file and simple migration path

**Technical Details**
- Language: Python 3.7+
- Backend: Flask, SQLAlchemy
- Internationalization: Flask-Babel
- Frontend: Bootstrap 5, Font Awesome, Jinja2 templates
- Dev/Prod: Flask built-in server for dev; compatible with Gunicorn/uWSGI for prod

**Structure**

- `app.py` — Flask app and routes
- `run.py` — Entrypoint (default port 5001)
- `requirements.txt` — Dependencies
- `templates/` — Jinja2 templates
- `translations/` — Flask-Babel translations

**Key Components**
- Task CRUD: forms and validation for creating/editing tasks
- Priority & Status Workflow: unified enums for UI and DB
- Due Dates: date display and overdue highlighting
- Internationalization: language switcher (EN/RU) and localized dates/strings
- Persistence: SQLite by default via SQLAlchemy
- UI/UX: responsive templates, clear navigation, delete confirmation

**Error Handling**
- Form input validation
- Proper 404/400 responses for invalid IDs
- Graceful DB errors (transaction rollbacks)
- Basic logging for create/update/delete operations
  
**Persistence**
- Local SQLite file (e.g., instance/app.db) by default
- Easy switch to other DBs via DATABASE_URL

#### Installation & Quick Start
```bash
# Clone and setup
git clone <repository-url>
cd task-manager

# Create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run (default port 5001)
python run.py
```
