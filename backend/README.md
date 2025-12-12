Backend Intern Assignment – Organization Management Service

This project implements a multi-tenant backend system for creating and managing organizations.
Each organization receives its own isolated MongoDB collection, and admin users authenticate using JWT.

This assignment follows all requirements outlined in the given PDF, including:

Dynamic collection creation

Master database for metadata

Organization CRUD operations

Admin login with JWT

Secure password hashing

Modular folder structure

🚀 Tech Stack
Backend Framework

FastAPI (Python)

Database

MongoDB (Motor async driver)

Authentication

JWT (JSON Web Tokens)

Bcrypt password hashing

Other

Pydantic schemas

Modular routing

Class-based utilities

📁 Project Structure
backend/
│── app/
│   ├── main.py
│   ├── models/
│   │     ├── org.py
│   │     └── user.py
│   ├── routes/
│   │     ├── auth_routes.py
│   │     └── org_routes.py
│   ├── schemas/
│   │     ├── auth_schema.py
│   │     └── org_schema.py
│   ├── utils/
│   │     ├── auth.py          # JWT handler
│   │     ├── hashing.py       # bcrypt helpers
│   │     ├── config.py        # environment variables
│   │     └── database.py      # MongoDB setup
│── README.md