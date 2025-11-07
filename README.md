#  MiniCommerce — Full Stack Web Application

A scalable full-stack project built with **Django REST Framework**, **PostgreSQL**, and **Docker**.  
It includes JWT authentication, RESTful APIs, CI/CD hooks, and a modular architecture ready for Angular or React frontend integration.

---

##  Features

-  **JWT-based Authentication**
-  **RESTful APIs** built with Django REST Framework
-  **PostgreSQL** database
-  **Dockerized** backend with Compose (web + db)
-  **Automated Testing** using PyTest + Django Test Framework
-  Ready for deployment on AWS / Render / DigitalOcean
-  Clean modular apps: `users` and `shop`
-  CI/CD pipeline via GitHub Actions

---

##  Project Structure
minicommerce/
├── backend/
│   ├── apps/
│   │   ├── users/         # Authentication + custom User model
│   │   ├── shop/          # Product and Order management
│   ├── docker-compose.yml # Docker config (web + db)
│   ├── Dockerfile         # Web container definition
│   ├── requirements.txt   # Python dependencies
│   ├── manage.py
│   ├── .env               # Environment variables (excluded from git)
│   └── …
├── tests/
│   ├── test_auth.py
│   ├── test_shop.py
│   └── …
├── Makefile               # Simple dev commands
├── .gitignore
├── README.md
└── …

---

##  Installation & Setup

 1. Clone the Repository
git clone https://github.com/<your-username>/minicommerce.git
cd minicommerce

 2. Create the Environment File
cd backend
cat > .env <<'EOF'
SECRET_KEY=replace_me_for_dev
DEBUG=True
DATABASE_NAME=minicommerce
DATABASE_USER=postgres
DATABASE_PASSWORD=postgres
DATABASE_HOST=db
DATABASE_PORT=5432
ZOHO_API_KEY=placeholder_zoho_key
EOF

 3. Build and Run with Docker
docker compose --env-file .env -f docker-compose.yml up -d --build

 4. Apply Migrations
docker compose --env-file .env -f docker-compose.yml exec web python manage.py migrate

 5. Run Tests
docker compose --env-file .env -f docker-compose.yml exec web pytest -q

### Development Notes
	•	Default superuser can be created with:
    docker compose exec web python manage.py createsuperuser

    •	The backend runs on http://localhost:8000/
	•	The Postgres DB is accessible at localhost:5432
	•	Use pytest -q -vv for detailed test output
	•	.env and .venv are excluded via .gitignore (keep credentials local!)

### Tech Stack
Layer               Technology

Backend             Python 3.11, Django 4.x, Django REST Framework

Database            PostgreSQL

Auth                JWT (SimpleJWT)

Containerization    Docker & Docker Compose

Testing             PyTest, pytest-django

Deployment Ready    AWS EC2 / Render / DigitalOcean

#Deployment Notes
To deploy on a remote server:
# Copy files to server
scp -r minicommerce user@server:/var/www/

# Build and start
cd /var/www/minicommerce/backend
docker compose --env-file .env -f docker-compose.yml up -d --build
# Ensure environment variables are correctly set in .env on the server.

### AUTHOR
GliesE-456



