# Z3Tracking

Z3Tracking is a full-stack personal finance application built with:

-   **Django** (Backend API)
-   **PostgreSQL** (Database)
-   **Next.js** (Frontend)
-   **Docker & Docker Compose** (Development environment)

This project is fully containerized to ensure consistent development
across all team members.

------------------------------------------------------------------------

## 🚀 Tech Stack

-   Python 3.13
-   Django
-   PostgreSQL 17
-   Node.js 22
-   Next.js
-   Docker
-   Docker Compose

------------------------------------------------------------------------

## 🏗️ Project Structure

    z3tracking/
    │
    ├── backend/              # Django project
    │   ├── Dockerfile
    │   └── ...
    │
    ├── frontend/             # Next.js project
    │   ├── Dockerfile
    │   └── ...
    │
    ├── docker-compose.yml
    ├── .env                  # Local environment variables (not committed)
    ├── .env.example          # Template for environment variables
    └── README.md

------------------------------------------------------------------------

## ⚙️ Setup Instructions (Development)

### 1️⃣ Clone the repository

``` bash
git clone <repo-url>
cd z3tracking
```

------------------------------------------------------------------------

### 2️⃣ Create your environment file

Copy the example:

``` bash
cp .env.example .env
```

Update the values inside `.env` as needed.

------------------------------------------------------------------------

### 3️⃣ Build and start containers

``` bash
docker compose up -d --build
```

This will:

-   Build backend image
-   Build frontend image
-   Pull PostgreSQL image
-   Start all services

------------------------------------------------------------------------

### 4️⃣ Run migrations

``` bash
docker compose exec backend python manage.py migrate
```

------------------------------------------------------------------------

### 5️⃣ Create superuser

``` bash
docker compose exec backend python manage.py createsuperuser
```

------------------------------------------------------------------------

## 🌐 Access the Application

-   Frontend: http://localhost:3000
-   Django Admin: http://localhost:8000/admin

------------------------------------------------------------------------

## 🗄️ Database

PostgreSQL runs inside Docker.

Each developer has: - Their own local database - Their own Docker
volume - Their own superuser

Database data is **not shared between developers**.

------------------------------------------------------------------------

## 🧹 Stopping the Environment

Stop containers:

``` bash
docker compose down
```

Stop and remove database volume (⚠ deletes all local DB data):

``` bash
docker compose down -v
```

------------------------------------------------------------------------

## 🔐 Environment Variables

Environment variables are managed through `.env`.

`.env` is ignored by Git.

`.env.example` is committed to help team members configure their
environment.

------------------------------------------------------------------------

## 🧠 Development Notes

-   Containers communicate internally using service names (e.g., `db`).
-   Backend connects to PostgreSQL using `POSTGRES_HOST=db`.
-   Ports are mapped from container → host using Docker Compose.
-   This setup is optimized for development (not production).

------------------------------------------------------------------------

## 📦 Future Improvements

-   Production Docker setup (Gunicorn + Nginx)
-   CI/CD pipeline
-   Deployment to cloud provider
-   Separate staging environment
