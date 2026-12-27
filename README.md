# 🏋️ Gym Management System

A backend web application built using Python, Django, Django REST Framework and MySQL. This project provides a foundation for managing gym-related data through a RESTful API.

## 📌 About the Project

The Gym Management System is developed to explore backend web development using Django and Django REST Framework. It demonstrates the integration of a Django application with a MySQL database, environment-based configuration and REST API development.

## 🛠️ Technologies Used

- **Python** – Programming language
- **Django** – Backend web framework
- **Django REST Framework** – REST API development
- **MySQL** – Database management
- **PyMySQL** – Python MySQL connectivity
- **python-dotenv** – Environment variable management
- **Git & GitHub** – Version control and project hosting

## ✨ Project Highlights

- Django-based backend architecture
- REST API development using Django REST Framework
- MySQL database integration
- Environment variables for sensitive configuration
- Organized project and application structure
- Dependency management using `requirements.txt`

## 📂 Project Structure

```text
gym_management_system/
│
├── gymApi/               # Django application
├── gym_management/       # Project configuration
├── .gitignore            # Files excluded from Git
├── manage.py             # Django management utility
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shravanisawant24-byte/gym_management_system.git
cd gym_management_system
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

**macOS/Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and configure your Django secret key and MySQL database credentials according to the project's settings.

Make sure your MySQL database is created before running migrations.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🔐 Security

Sensitive configuration is managed through environment variables. The `.env` file is excluded from version control using `.gitignore`.

Never upload actual database passwords or secret keys to GitHub.

## 👩‍💻 Author

**Shravani Sawant**

- GitHub: [shravanisawant24-byte](https://github.com/shravanisawant24-byte)

---

⭐ If you find this project interesting, feel free to explore the repository!
