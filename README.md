# Finance Data Processing and Access Control Backend

## Objective
This project is a robust backend system for a finance dashboard. It handles user roles, permissions, financial records management, and provides summary-level analytics, built strictly adhering to the provided assignment guidelines.

## Tech Stack
* **Framework:** Python, Django, Django REST Framework (DRF)
* **Database:** SQLite (Chosen for simplicity and easy assessment as per guidelines)
* **Authentication:** JSON Web Tokens (JWT) using `djangorestframework-simplejwt`

## Core Features Implemented
1. **User & Role Management (RBAC):** Users are assigned roles (ADMIN, ANALYST, VIEWER).
2. **Financial Records Management:** Complete CRUD operations with Filtering, Searching, and Ordering.
3. **Dashboard Summary API:** Aggregated endpoints returning Total Income, Total Expenses, Net Balance, Category-wise totals, and Recent Activity.
4. **Access Control:** Custom DRF permissions enforce strict business rules based on user roles.
5. **Validation & Error Handling:** Custom serializers ensure data integrity (e.g., no negative amounts, no future dates).
6. **Optional Enhancements Included:** JWT Authentication, Soft Delete functionality, and API Pagination/Filtering.

## Setup Instructions
1. Clone the repository and navigate to the project directory.
2. Create and activate a virtual environment:
   `python -m venv env`
   `source env/bin/activate` (or `env\Scripts\activate` on Windows)
3. Install dependencies:
   `pip install django djangorestframework djangorestframework-simplejwt django-filter`
4. Apply database migrations:
   `python manage.py makemigrations`
   `python manage.py migrate`
5. Create a superuser (Admin) to start testing:
   `python manage.py createsuperuser`
6. Run the local development server:
   `python manage.py runserver`

## Assumptions & Tradeoffs Made
* **Assumption:** The prompt mentioned assigning "Roles". I used Django's Custom User model with a `role` field (Choices: ADMIN, ANALYST, VIEWER) instead of Django's default 'Groups' because a single-field role check is cleaner and faster for this specific lightweight assignment.
* **Tradeoff (Database):** Used SQLite for ease of evaluation. In a production environment, I would migrate this to PostgreSQL to handle concurrent financial transactions and more complex aggregation queries better.
* **Assumption (Soft Delete):** When a record is deleted, it is marked as `is_deleted=True` rather than being wiped from the database. This is standard financial compliance practice. The analytics dashboard ignores these soft-deleted records.

## API Endpoints List
* `POST /api/token/` - Get JWT token (Login)
* `GET /api/dashboard/summary/` - Get financial aggregates (Requires Admin/Analyst token)
* `GET/POST /api/records/` - List/Create records (Creation requires Admin token)
* `GET/PUT/DELETE /api/records/{id}/` - Manage specific record
* `GET/POST /api/users/` - Manage users (Requires Admin token)
