# CampusDesk – Student Management System

A beginner-friendly student record management web application built with **Python, FastAPI, SQLite, Jinja2, HTML and CSS**.

CampusDesk provides a simple dashboard where users can add student records, view profiles, update information, delete records, search by name and filter by course.

## Features

- Dashboard with total students, present students and average marks
- Add, view, edit and delete student records (CRUD)
- Search students by name
- Filter the directory by course
- Track attendance status
- Responsive layout for desktop, tablet and mobile
- SQLite database is created automatically on first run
- Basic input validation for age, marks and student name

## Technology stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Web application framework |
| SQLite | Database |
| Jinja2 | Dynamic HTML templates |
| HTML5 | Page structure |
| CSS3 | Styling and responsive layout |

## Project structure

```text
Student_Management_System/
│
├── main.py                 # FastAPI routes and application logic
├── students.db             # Created automatically when the app runs
├── requirements.txt        # Python dependencies
├── .gitignore
│
├── templates/
│   ├── base.html           # Shared page layout and navigation
│   ├── home.html           # Dashboard and student directory
│   ├── add.html            # Add student form
│   ├── edit.html           # Edit student form
│   ├── student.html        # Individual student profile
│   └── not_found.html      # Missing-record page
│
└── static/
    └── style.css           # Shared responsive styles
```

## Run locally

### 1. Download or clone the project

```bash
git clone YOUR_REPOSITORY_URL
cd Student_Management_System
```

If you downloaded the ZIP file, extract it and open the `Student_Management_System` folder in VS Code.

### 2. Create a virtual environment

**macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**
```bash
python -m venv venv
venv\\Scripts\\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
uvicorn main:app --reload
```

### 5. Open in your browser

Visit: http://127.0.0.1:8000

The SQLite database and `students` table are created automatically when the application starts.

## Learning outcomes

This project is useful for students who want to practise:

- Creating routes with FastAPI
- Receiving form data from HTML pages
- Connecting Python applications to SQLite
- Performing CRUD operations using SQL
- Rendering dynamic pages with Jinja2
- Organising templates and static files
- Building a responsive user interface

## Future improvements

- Login and role-based access
- Export student records to CSV or Excel
- Pagination for large student lists
- More detailed attendance reports
- Unit tests and automated testing

## Note

This is an educational project. It is intended for local learning and demonstration, not production use with real student personal data.
