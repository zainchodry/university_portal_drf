# University Study Portal

This is a **University Study Portal** built using **Django**, **Django REST Framework (DRF)**, and **Simple JWT** for authentication. The portal allows students to submit admission applications and staff/professor/admin users to review and update the applications.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Technologies Used](#technologies-used)
4. [Installation](#installation)
5. [Project Structure](#project-structure)
6. [Accounts App](#accounts-app)
7. [Admissions App](#admissions-app)
8. [Authentication with JWT](#authentication-with-jwt)
9. [API Endpoints](#api-endpoints)
10. [Postman JSON Examples](#postman-json-examples)
11. [Roles and Permissions](#roles-and-permissions)
12. [Future Enhancements](#future-enhancements)

---

## Project Overview

This project is a University Admission Portal where:

* **Students** can register, login, and submit admission applications.
* **Staff/Professors/Admins** can review applications and update their status.
* **JWT Authentication** is used for secure API access.

The system supports **role-based access control** to ensure that only authorized users can perform certain actions.

---

## Features

* User registration and login with email and password.
* Role-based access control (student, staff, professor, admin).
* JWT-based authentication.
* Students can submit admission applications.
* Staff/professors/admins can review and update applications (status, remarks).
* Students can view the status of their applications.
* Secure password change functionality.

---

## Technologies Used

* Python 3.8
* Django 4.x
* Django REST Framework
* djangorestframework-simplejwt
* PostgreSQL / SQLite
* Postman for API testing

---

## Installation

1. Clone the repository:

```bash
git clone university_portal_drf.git
cd university_portal_drf
```

2. Create a virtual environment and activate it:

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create a superuser:

```bash
python manage.py createsuperuser
```

6. Run the development server:

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser or use Postman to test APIs.

---

## Project Structure

```
university_portal/
├── accounts/             # User management app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── ...
├── admissions/           # Admission application app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── ...
├── university_portal/    # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── manage.py
└── requirements.txt
```

---

## Accounts App

### Features

* User registration (`student`, `staff`, `professor`, `admin`)
* Login with JWT authentication
* Password change
* Profile management

### User Model

* `firstname`, `lastname`, `email`, `role`, `is_active`, `is_staff`
* Custom `UserManager` for creating users and superusers

### Serializers

* `RegisterSerializer` - Handles user registration with validation.
* `ChangePasswordSerializer` - Handles password changes.

### Views

* `RegisterView` - API for user registration
* `UserView` - API to get logged-in user details
* `PasswordChangeView` - API for password change

---

## Admissions App

### Features

* Students submit admission applications.
* Applications include `statement_of_purpose`, `previous_education`, `department`, etc.
* Staff/professor/admin can update application `status` and add `remarks`.
* Students can view the status of their own applications.

### Models

* `AdmissionApplication` with fields: `student`, `department`, `statement_of_purpose`, `previous_education`, `status`, `reviewed_by`, `remarks`, `applied_date`

### Serializers

* `AdmissionApplicationSerializer` - Handles serialization of admission applications with related fields (student_name, reviewer_name, department_name).

### Views

* `ReviewApplicationView` - Allows authorized users to update application status and remarks.
* Supports PATCH for partial updates.

---

## Authentication with JWT

In `settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}
```

Endpoints for JWT:

* `POST /api/token/` - Get access and refresh tokens
* `POST /api/token/refresh/` - Refresh access token

---

## API Endpoints

### Accounts

| Method | Endpoint              | Description             | Role          |
| ------ | --------------------- | ----------------------- | ------------- |
| POST   | /api/register/        | Register new user       | All           |
| POST   | /api/token/           | Login and get JWT token | All           |
| POST   | /api/token/refresh/   | Refresh JWT token       | All           |
| PATCH  | /api/password-change/ | Change password         | Authenticated |
| GET    | /api/user/            | Get logged-in user info | Authenticated |

### Admissions

| Method | Endpoint                         | Description                  | Role                  |
| ------ | -------------------------------- | ---------------------------- | --------------------- |
| POST   | /api/admissions/apply/           | Submit admission application | Student               |
| GET    | /api/admissions/my-applications/ | View own applications        | Student               |
| GET    | /api/admissions/all/             | View all applications        | Staff/Professor/Admin |
| PATCH  | /api/review/<id>/                | Update status and remarks    | Staff/Professor/Admin |
| DELETE | /api/admissions/delete/<id>/     | Delete own application       | Student/Admin         |

---

## Postman JSON Examples

### Submit Admission Form

```json
{
    "full_name": "Zain Choudry",
    "email": "zain@example.com",
    "course": "Bachelor of Computer Science",
    "previous_qualification": "Intermediate in Pre-Engineering",
    "statement": "I am passionate about computer science and eager to learn software development."
}
```

### Update Application Status (PATCH)

```json
{
    "status": "approved",
    "remarks": "Excellent candidate with strong academics."
}
```

---

## Roles and Permissions

* `Student` → submit applications, view own applications
* `Staff` / `Professor` → review applications, update status and remarks
* `Admin` → review applications, manage all users

---

## Future Enhancements

* Add notifications when application status is updated
* Add multiple reviewers per application
* Add course selection and seat availability
* Integrate email verification for registration
* Add frontend (React/Vue) to interact with API

---

**Author:** Zain Choudry
**Date:** 2025-11-09

---

**Note:** This README is ready to use for your project setup and API testing with Postman.
