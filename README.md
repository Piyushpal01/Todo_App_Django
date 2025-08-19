# 📝 Django ToDo App

A simple yet powerful ToDo application built entirely using **Django**. It includes user authentication and full CRUD functionality for managing personal tasks.

---

## 🚀 Features

- 🔐 User Registration and Login
- 🔓 Secure Logout Functionality
- ✅ Create, Read, Update, and Delete (CRUD) for ToDo tasks
- 📌 Mark tasks as completed/incomplete
- 🗂️ User-specific task management (each user sees only their tasks)
- 📱 Clean and responsive UI (Django templates + Tailwind CSS)

---

## 🛠️ Tech Stack

- **Backend**: Django (Python)
- **Frontend**: Django Templates + HTML + CSS
- **Database**: SQLite (default Django DB)
- **Authentication**: Django's built-in user auth system

---

## ⚙️ Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/django-todo-app.git
   cd django-todo-app
   
2. python -m venv venv
   ```
   source venv/bin/activate  # Windows: venv\Scripts\activate

3. Install dependencies
   ```
   pip install -r requirements.txt

4. Run migrations
   ```
   python manage.py migrate

5. Start the development server
   ```
   python manage.py runserver

