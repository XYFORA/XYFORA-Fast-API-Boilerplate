# XYFORA Fast API App Boilerplate

## 👤 Author

<a href="https://github.com/AhmedShaykh" target="_blank"><strong>AHMED SALEEM SHAIKH</strong></a> | Co-Founder Of <a href="https://xyfora-website.vercel.app/" target="_blank"><strong>XYFORA AB</strong></a>

A lightweight and scalable starter template for building modern REST APIs using **FastAPI**, **SQLAlchemy**, and **PostgreSQL**. Designed with a clean project structure and best practices, it helps developers quickly set up production-ready backend applications with minimal configuration.

---

## ✨ Features

* ⚡ FastAPI-powered high-performance APIs
* 🗄️ SQLAlchemy ORM integration
* 🐘 PostgreSQL database support
* ✅ Pydantic request validation
* 🌐 CORS middleware configuration
* 🔒 Centralized exception handling
* 📁 Modular and scalable folder structure
* 🔧 Environment variable management with python-dotenv
* 📚 Automatic Swagger & ReDoc API documentation
* 🚀 Ready for authentication and authorization implementation

---

## 📦 Requirements

* Python 3.10+
* PostgreSQL

---

## 🛠️ Installation

### Clone the Repository

```bash
git clone https://github.com/XYFORA/XYFORA-Fast-API-Boilerplate.git

cd xyfora-fast-api-boilerplate
```

### Create Virtual Environment

```bash
uv venv
```

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
uv pip install -r requirements.txt
```

---

## 📄 Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg2://postgres:password@localhost:5432/database_name
```

---

## ▶️ Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

## 📚 API Documentation

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

---

## 📂 Project Structure

```text
.
├── src
│   ├── config
│   │   └── db.py
│   ├── models
│   ├── routes
│   ├── schemas
│   └── app.py
├── .env
├── main.py
├── requirements.txt
└── README.md
```

---

## 📋 Dependencies

```txt
python-dotenv
fastapi
uvicorn
sqlalchemy
psycopg2-binary
```