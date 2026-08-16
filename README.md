# Django User Manager

A simple backend application built with Django for managing users through a CRUD-style HTTP interface.

This project was developed as part of my learning path in modern Python backend development and represents a Django-based evolution of a previous Flask CRUD application.

The main goal of the project is to understand the core concepts of Django, including project structure, URL routing, views, models, migrations, ORM, relationships, validation, error handling, administration, and automated testing.

---

## Features

The application currently supports:

- Create users
- Retrieve all users
- Retrieve a single user by ID
- Update users
- Delete users
- Filter users by name
- Filter users by email
- JSON request and response handling
- Input validation
- HTTP error handling
- Django ORM
- Database migrations
- Model relationships
- Django Admin
- Automated tests

---

## Tech Stack

- Python
- Django
- SQLite
- Django ORM
- Git
- GitHub

The project also includes a small Python HTTP client using the `requests` library for interacting with the application during development.

---

## Architecture

The application follows Django's standard separation between URL routing, views, models, and database access.

```text
Client
  |
  v
URL Router
  |
  v
View
  |
  v
Django ORM
  |
  v
Model
  |
  v
SQLite Database
  |
  v
Response
```

Unlike the previous Flask implementation, database access is handled through Django's ORM instead of writing SQL queries directly.

For example:

```python
User.objects.all()
```

instead of:

```sql
SELECT * FROM users;
```

---

## Project Structure

```text
django-user-manager/
|
|-- manage.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- myproject/
|   |-- __init__.py
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   `-- wsgi.py
|
`-- users/
    |-- migrations/
    |-- __init__.py
    |-- admin.py
    |-- apps.py
    |-- models.py
    |-- tests.py
    |-- urls.py
    `-- views.py
```

Local development files such as the virtual environment and SQLite database are excluded from version control through `.gitignore`.

---

## Data Model

The main model used by the application is `User`.

A user contains:

```text
User
|
|-- id
|-- nome
`-- email
```

Django automatically manages the primary key.

The project also explores relationships between models using Django's ORM, including `ForeignKey` relationships.

---

## API Endpoints

### Users collection

#### Get all users

```http
GET /users/
```

Returns the list of users.

Example response:

```json
{
    "users": [
        {
            "id": 1,
            "nome": "Fabio",
            "email": "fabio@email.it"
        }
    ]
}
```

#### Create a user

```http
POST /users/
```

Example request body:

```json
{
    "nome": "Anna",
    "email": "anna@email.it"
}
```

Successful creation returns HTTP status:

```text
201 Created
```

---

### Single user

#### Get user by ID

```http
GET /users/<id>/
```

Example:

```text
GET /users/1/
```

#### Update user

```http
PUT /users/<id>/
```

Example request:

```json
{
    "nome": "Fabio Updated",
    "email": "fabio.updated@email.it"
}
```

#### Delete user

```http
DELETE /users/<id>/
```

---

## Filtering

Users can be filtered using query parameters.

### Filter by name

```text
GET /users/?nome=Fabio
```

### Filter by email

```text
GET /users/?email=fabio@email.it
```

### Combine filters

```text
GET /users/?nome=Fabio&email=fabio@email.it
```

Filtering is implemented using Django QuerySets:

```python
users = users.filter(nome=nome)
```

---

## HTTP Status Codes

The application uses standard HTTP status codes.

| Status | Meaning |
|---|---|
| `200` | Request completed successfully |
| `201` | Resource created successfully |
| `400` | Invalid client request |
| `404` | Resource not found |
| `405` | HTTP method not supported |
| `500` | Internal server error |

---

## Validation and Error Handling

The application performs basic validation of incoming JSON data.

For example, `nome` and `email` are required when creating a user.

Example error response:

```json
{
    "error": "Nome obbligatorio"
}
```

Invalid JSON is also handled and returns:

```json
{
    "error": "JSON non valido"
}
```

with HTTP status:

```text
400 Bad Request
```

---

## Django ORM

Database operations are performed using Django's ORM.

Examples:

Retrieve all users:

```python
User.objects.all()
```

Retrieve one user:

```python
User.objects.get(id=1)
```

Filter users:

```python
User.objects.filter(nome="Fabio")
```

Create a user:

```python
User.objects.create(
    nome="Fabio",
    email="fabio@email.it"
)
```

Update a user:

```python
user.nome = "New Name"
user.save()
```

Delete a user:

```python
user.delete()
```

The project also explores QuerySet operations such as:

```python
.filter()
.exclude()
.order_by()
.count()
.exists()
.first()
```

---

## Migrations

Changes to Django models are managed through migrations.

Create migrations:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

This allows the database structure to evolve together with the application models.

---

## Django Admin

The project uses Django's built-in administration interface.

Create an administrator account with:

```bash
python manage.py createsuperuser
```

Start the server:

```bash
python manage.py runserver
```

Then visit:

```text
http://127.0.0.1:8000/admin/
```

The admin interface can be used to inspect and manage application data.

---

## Automated Tests

The project includes automated tests using Django's built-in testing framework.

The test suite covers:

- GET all users
- GET single user
- User not found (`404`)
- Filtering by name
- Filtering by email
- User creation
- Missing name validation
- Missing email validation
- Invalid JSON
- User update
- User deletion

Run all tests with:

```bash
python manage.py test
```

The tests run against an isolated test database and do not modify the development database.

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

Enter the project directory:

```bash
cd django-user-manager
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Git Bash on Windows:

```bash
source .venv/Scripts/activate
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Run the automated tests

```bash
python manage.py test
```

### 7. Start the development server

```bash
python manage.py runserver
```

The development server will normally be available at:

```text
http://127.0.0.1:8000/
```

---

## Development Client

The repository also includes a small Python client used during development to interact with the application over HTTP.

It demonstrates how an external Python application can communicate with a Django backend using HTTP requests.

This helps illustrate the separation between:

```text
Client
   |
   | HTTP
   v
Django Backend
   |
   v
Database
```

---

## From Flask to Django

This project was created after developing a similar CRUD application with Flask.

The Flask version used a structure conceptually similar to:

```text
Client
  |
  v
Routes
  |
  v
Service
  |
  v
Database Layer
  |
  v
SQLite
```

The Django version introduces Django's standard architecture:

```text
Client
  |
  v
URL Configuration
  |
  v
Views
  |
  v
Models / ORM
  |
  v
Database
```

Building both versions helped highlight the differences between a lightweight framework such as Flask and Django's more structured approach.

---

## What I Learned

This project helped me consolidate several backend development concepts:

- Django project and application structure
- URL routing
- Function-based views
- HTTP methods
- REST-style endpoints
- JSON requests and responses
- Models
- Database migrations
- Django ORM
- QuerySets
- Database relationships
- CRUD operations
- Query parameters
- Input validation
- Error handling
- HTTP status codes
- Django Admin
- Automated testing
- Client/server architecture
- Virtual environments
- Dependency management
- Git and GitHub workflow

---

## Future Improvements

Possible future improvements include:

- Django REST Framework
- Serializers
- Authentication
- Authorization and permissions
- Class-based views
- PostgreSQL
- Pagination
- More advanced filtering
- Improved validation
- API documentation
- Deployment
- CI/CD

---

## Project Purpose

This is a learning and portfolio project focused on understanding the foundations of Django backend development.

It is intentionally kept relatively small so that the core concepts and architecture remain easy to understand.

The project is not intended to represent a production-ready user management system.
