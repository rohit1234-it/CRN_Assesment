# 🚀 CRN_Assesment - Django REST API with JWT Authentication

A backend RESTful API project built using **Django**, **Django REST Framework (DRF)**, and **JWT authentication**.  
This project demonstrates CRUD operations, secure authentication, and API development best practices.

---

## 📌 Features

- 🔐 JWT Authentication (Login & Token Refresh)
- 👤 User Authentication System
- 📦 Product CRUD API (Create, Read, Update, Delete)
- 🛡️ Permission control using DRF (`IsAuthenticatedOrReadOnly`)
- ⚡ RESTful API architecture
- 🗄️ SQLite database integration
- 🔄 Token-based authentication system

---

## 🛠️ Tech Stack

- Python 3.x
- Django 6.x
- Django REST Framework
- SimpleJWT
- SQLite

---

## 📁 Project Structure


CRN_Assesment/
│── CRN1/ # Main Django project settings
│── products/ # Product app (API logic)
│── accounts/ # Authentication app (if used)
│── manage.py
│── db.sqlite3


---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/rohit1234-it/CRN_Assesment.git
cd CRN_Assesment
2. Create virtual environment
python -m venv venv

Activate environment:

Windows:
venv\Scripts\activate
3. Install dependencies
pip install django djangorestframework djangorestframework-simplejwt
4. Run migrations
python manage.py makemigrations
python manage.py migrate
5. Create superuser
python manage.py createsuperuser
6. Start server
python manage.py runserver

🔐 Authentication Flow (JWT)
➤ Get Access Token
POST /api/jwt/token/

Request Body:
{
  "username": "your_username",
  "password": "your_password"
}

Response:
{
  "access": "access_token",
  "refresh": "refresh_token"
}

➤ Refresh Token
POST /api/jwt/refresh/


📡 API Endpoints
Method	Endpoint	Description
GET	/api/products/	List all products
POST	/api/products/	Create product
GET	/api/products/id	Retrieve product
PUT	/api/products/id	Update product
DELETE	/api/products/id	Delete product

🔒 Permissions
Authenticated users → Can create, update, delete
Anonymous users → Read-only access

Configured using:
IsAuthenticatedOrReadOnly


👨‍💻 Author
Rohit Kasar
Full Stack Developer (Django + React Learning Path)
Focus: Backend Development & API Design

🚀 Future Improvements
Add React frontend integration
Deploy project on cloud (Render / PythonAnywhere)
Add role-based access (Admin/User)
Add Swagger / API documentation
Switch to PostgreSQL for production

⭐ Support
If you like this project, please give it a ⭐ on GitHub and share feedback!
