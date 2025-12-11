# leave-management-system
A full-featured Leave Management System built using Python Django, enabling Employees and Managers to efficiently handle leave applications, approvals, tracking, and dashboards.
This project fulfills real-world HR workflows and is designed with clean architecture, Bootstrap styling, and MySQL/SQLite support.

Features
👨‍💼 Employee Features

Apply for leave (Casual, Sick, Earned)
View leave balance (Total, Used, Remaining)
View leave application history
Cancel pending leave requests
Responsive and user-friendly dashboard

👨‍🏫 Manager Features

Manager-specific dashboard
View pending leave requests from employees
Approve / Reject leave with comments
View team leave calendar


Technology Stack Used
Backend

Python 3.x
Django 4.x
Django ORM

Frontend

HTML, CSS
Bootstrap 5
JavaScript

Database
SQLite (default for development)
MySQL (optional for production)

Tools

GitHub
VS Code
PythonAnywhere / Render for deployment

🗄 Database Setup Instructions
Default: SQLite

The project runs with SQLite automatically.
Optional: MySQL Setup
1.Install MySQL Server
2.Install PyMySQL
  pip install pymysql
3.Add this to settings.py:
  import pymysql
  pymysql.install_as_MySQLdb()
4.Update DATABASES:
  DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'leave_management',
        'USER': 'root',
        'PASSWORD': '1234',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
5.Run:
  python manage.py migrate

▶ Step-by-Step Instructions to Run Locally
1️⃣ Clone the repository
  git clone https://github.com/vishwatigar16/leave-management-system.git
  cd leave-management-system
2️⃣ Create virtual environment
  python -m venv env
  env\Scripts\activate     # Windows
3️⃣ Install dependencies
   pip install -r requirements.txt
4️⃣ Apply migrations
  python manage.py migrate
5️⃣ Create superuser
  python manage.py createsuperuser
6️⃣ Start the server
  python manage.py runserver
Open in browser:
👉 http://127.0.0.1:8000/

DECISIONS.md
1. Why Django?

Django provides built-in authentication, ORM, secure models, and fast development. It suits enterprise-style leave processing systems.

2. Why use SQLite for development?

SQLite requires zero configuration and works immediately. It avoids setup issues for evaluators/testing.

3. Why optional MySQL support?

MySQL is better for production environments due to performance, scalability, and concurrency.

4. Why separate Employee and Manager dashboards?

Different roles require different workflows.
Employees apply for leave while managers approve/reject, so separation improves UX and security.

5. Why Bootstrap for UI?

Bootstrap provides clean, responsive components with minimal custom CSS. It speeds up development and ensures uniform styling.

6. Why use a LeaveBalance model?

Storing totals, used, and remaining leave avoids recalculation and makes dashboard performance fast.

7. Why block managers from approving their own leave?

To avoid conflict of interest and maintain HR policy compliance.

8. Why use Django ORM instead of raw SQL?

ORM improves security, readability, and database portability (SQLite → MySQL).

.

📘 3. requirements.txt

Add this file:

Django==4.2
pymysql==1.1.2
sqlparse
asgiref
tzdata


🧾 4. Multiple Commit Strategy (Required for Evaluation)

Use these commit messages in order:

Initial project setup
Added accounts app with authentication
Implemented leave models and leave balance logic
Created manager review and approval system
Added employee and manager dashboards
Improved UI with Bootstrap templates
Fixed leave balance update logic
Added README.md and DECISIONS.md
Prepared project for deployment
  
