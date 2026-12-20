# Django Blog Application

A server-rendered blog CRUD application built with Django and SQLite.

## Features

- Create, update, list, and view blog posts
- Upload blog images
- Store publisher, rating, publication date, and description data
- Django template-based responsive views
- Django admin support

## Tech Stack

- Django 5
- Python
- SQLite
- Django Templates
- HTML/CSS
- Pillow

## Setup

### Software to install

1. Install Python 3.10 or newer from https://www.python.org/downloads/.
2. During installation on Windows, select **Add Python to PATH**.
3. Install Git if you plan to clone or update the repository.
4. Use VS Code or another text editor.

Verify:

```bash
python --version
python -m pip --version
```

### Install project dependencies

```bash
cd BlogApplication/Blog
python -m venv .venv
```

Activate the virtual environment:

- Windows: `.venv\Scripts\activate`
- macOS/Linux: `source .venv/bin/activate`

Then install and initialize:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

Create an administrator account:

```bash
python manage.py createsuperuser
```

## Usage

Use the create form to add a post, return to the list page to inspect posts, open a post for details, and use Django admin for model management.

## Impact

The project demonstrates Django MVT architecture, model relationships, forms, file uploads, migrations, routes, and server-rendered CRUD workflows.
