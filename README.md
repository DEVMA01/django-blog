# Django Blog Application

A full-featured blog application built with Django, allowing users to create accounts, publish posts, manage their profiles, and interact with blog content.

## Features

- User registration, login, and logout
- User profile management
- Profile picture uploads
- Create, view, update, and delete blog posts
- View posts by individual authors
- Pagination
- Password reset functionality through email
- Image resizing using Pillow
- Amazon S3 integration for media file storage

## Technologies Used

- Python
- Django 6.1.1
- HTML
- CSS
- Pillow
- Amazon S3
- Gmail SMTP
- Git and GitHub

## Project Structure

django_project/
├── blog/
├── users/
├── django_project/
├── manage.py
├── requirements.txt
├── .env.example
└── README.md


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/DEVMA01/django-blog.git
cd django_project
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a guide.

Add your required Django, AWS S3, and email configuration values.

Never commit your actual credentials to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create a superuser

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Visit:

http://127.0.0.1:8000/

## Storage

The application integrates Amazon S3 for media file storage. Uploaded profile pictures are processed in memory using Pillow before being saved through Django's storage backend.

## Future Improvements

- Django REST Framework API
- Automated testing
- Search functionality
- Comments and likes
- Deployment to a production environment

## Author

DEVMA01

GitHub: https://github.com/DEVMA01