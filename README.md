# BookTracker – Personal Book Reading Tracker

A web application built with Django that helps users organize their personal book collections, track their reading progress, and write reviews for completed books.

Each user has a private reading dashboard where they can manage their books and monitor their reading activity.

## Features

- User registration, login, and logout.
- Add, view, update, and delete books.
- Manage books with three reading statuses:
  - Want to Read
  - Currently Reading
  - Completed
- Add a rating (1–5 stars) and written review for completed books.
- User-specific book collections.
- Input validation and success/error messages.
- Dashboard with reading statistics.
- Recent book activity tracking using Django signals.
- Redis caching for dashboard summary data.
- JSON API endpoint for reading statistics.
- PostgreSQL database integration.
- Django admin interface.
- Docker and Docker Compose support.

## Technologies Used

| Category | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, Django Templates |
| Database | PostgreSQL |
| Caching | Redis |
| API | Django JSON Response |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |
| Image Registry | Docker Hub |

## Project Structure

```text
book_tracker/
│
├── books/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── signals.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
├── static/
├── .dockerignore
├── .env.example
├── .gitignore
├── compose.yaml
├── Dockerfile
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

Install the following before running the application locally:

- Python 3.10 or later
- PostgreSQL
- Redis
- Git

### 1. Clone the repository

```bash
git clone https://github.com/suvetharani-c-xor/BookTracker.git
cd BookTracker
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Update `.env` with your own Django secret key, PostgreSQL credentials, database details, and other required settings.

Never upload the actual `.env` file to GitHub.

### 5. Run database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator

```bash
python manage.py createsuperuser
```

### 7. Start the Django development server

```bash
python manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/

## Running with Docker Compose

Docker Compose runs the Django application, PostgreSQL database, and Redis as separate services.

### 1. Configure environment variables

Create and configure your `.env` file using `.env.example`.

### 2. Build and start containers

```bash
docker compose up --build -d
```

### 3. Apply migrations

```bash
docker compose exec web python manage.py migrate
```

### 4. Create an administrator

```bash
docker compose exec web python manage.py createsuperuser
```

### 5. Access the application

http://localhost:8011/

### Useful Docker commands

```bash
# View running containers
docker compose ps

# View application logs
docker compose logs web

# Stop containers
docker compose down

# Restart containers
docker compose restart

# Stop containers without deleting database data
docker compose down
```

PostgreSQL data is stored in a named Docker volume to preserve it across container restarts and container removal.

## Docker Hub

The application image is published on Docker Hub:

**Repository:** https://hub.docker.com/r/suvetharanic/booktracker

**Image:**

```bash
docker pull suvetharanic/booktracker:1.0
```

The image contains the Django application. PostgreSQL and Redis are separate services, so use the project's Docker Compose configuration to run the complete application stack.

## Application Architecture

### Frontend

The frontend is built using HTML, CSS, and Django Templates.

It is responsible for:
- Displaying pages and book information.
- Providing forms for registration and book management.
- Displaying dashboard statistics and reading activity.
- Showing validation messages and feedback.

### Backend

Django handles:
- User authentication and authorization.
- Application logic and request processing.
- Form validation.
- Database operations using Django ORM.
- Activity tracking using signals.
- Dashboard caching using Redis.
- JSON API responses.

### Request Flow

```text
User
  |
  v
Web Browser
  |
  v
Django URL Dispatcher
  |
  v
Django View
  |
  +------> Form Validation
  |
  +------> Django ORM ------> PostgreSQL
  |
  +------> Redis Cache
  |
  v
HTML Template / JSON Response
  |
  v
Web Browser
```

## Database Models and Relationships

### 1. Book

Stores the user's books.

Important fields:
- `id` – Primary key.
- `user_id` – Foreign key referencing the user.
- `title` – Book title.
- `author` – Author name.
- `notes` – Optional notes.
- `status` – Reading status.
- `created_at` – Creation timestamp.
- `updated_at` – Last update timestamp.

### 2. Review

Stores ratings and reviews for completed books.

Important fields:
- `id` – Primary key.
- `book_id` – One-to-one relationship with Book.
- `rating` – Rating between 1 and 5.
- `review_text` – Written review.
- `created_at` – Creation timestamp.
- `updated_at` – Last update timestamp.

### 3. BookActivity

Records book-related activities.

Important fields:
- `id` – Primary key.
- `user_id` – Foreign key referencing the user.
- `book_id` – Optional foreign key referencing Book.
- `book_title` – Book title at the time of the activity.
- `action` – Created, updated, or deleted.
- `timestamp` – Activity timestamp.

### Relationships

- One user can have multiple books.
- One book belongs to one user.
- One book can have one review.
- One user can have multiple activity records.
- A deleted book can retain its activity record because its `book` reference is set to NULL.

## HTTP Methods and Status Codes

| HTTP Method | Purpose |
|---|---|
| GET | Retrieve pages and information |
| POST | Submit forms and create or modify data |
| PUT | Replace a resource (not necessarily used by this application) |
| PATCH | Partially update a resource (not necessarily used by this application) |
| DELETE | Delete a resource (not necessarily used by this application) |

Common HTTP status codes:

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 302 | Redirect |
| 400 | Bad Request |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 500 | Internal Server Error |

## Application URLs

The application includes routes for:

| Feature | Purpose |
|---|---|
| Home | Landing page |
| Signup | Register a new user |
| Login | Authenticate a user |
| Logout | End the user session |
| Dashboard | Display reading statistics |
| Book List | Display the user's books |
| Book Detail | Display an individual book |
| Book Create | Add a new book |
| Book Update | Edit a book |
| Book Delete | Delete a book |
| Book Review | Add or update a review |
| Summary API | Return dashboard statistics in JSON |
| Admin | Django administration interface |

For the exact URL patterns, refer to `books/urls.py` and `config/urls.py`.

## Basic SQL Queries

The following are examples of PostgreSQL queries for the application's database.

### View all books

```sql
SELECT * FROM books_book;
```

### Find completed books

```sql
SELECT title, author
FROM books_book
WHERE status = 'completed';
```

### Count books by reading status

```sql
SELECT status, COUNT(*)
FROM books_book
GROUP BY status;
```

### Find reviews with book titles

```sql
SELECT b.title, r.rating, r.review_text
FROM books_book b
JOIN books_review r ON b.id = r.book_id;
```

### Find books belonging to a particular user

```sql
SELECT title, author, status
FROM books_book
WHERE user_id = 1;
```

Replace the example user ID with an actual user ID.

## Security

- Django authentication protects user-specific pages.
- Users can manage only their own books.
- CSRF protection is enabled for form submissions.
- Environment variables keep sensitive configuration outside source code.
- `.env` is excluded from Git using `.gitignore`.

## Future Improvements

Possible future enhancements include:
- Book cover image uploads.
- Search and filtering.
- Pagination.
- Reading goals and reminders.
- Exporting reading statistics.
- More detailed analytics.

## Author

Developed as a personal learning project to explore Django, PostgreSQL, Redis, REST-style JSON responses, Git, and Docker.
