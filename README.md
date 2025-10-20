# 🏫 School Management System

A simple **School Management System** built with **Django** that allows students, teachers, and staff to manage courses, announcements, and registrations efficiently.

---

## 🚀 Features

### 👩‍🎓 Student Portal
- Register and log in as a student.
- View available courses and register for them.
- View registration status (Approved / Pending).
- Access school announcements.

### 👨‍🏫 Teacher Portal
- Secure teacher login.
- Manage subjects and interact with course data. *(Future feature)*

### 🧑‍💼 Staff Portal
- Approve or reject student course registrations.
- Manage users (students, teachers, and staff).
- Post, edit, and delete announcements.

---

## 🧠 Tech Stack
- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, JavaScript (Bootstrap)
- **Database:** SQLite (default Django DB)
- **Version Control:** Git & GitHub

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Collins096/school_management.git
cd school_management


2️⃣ Create and Activate Virtual Environment
python -m venv .venv
.venv\Scripts\activate   # For Windows
source .venv/bin/activate  # For macOS/Linux

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Apply Migrations
python manage.py makemigrations
python manage.py migrate

5️⃣ Create a Superuser
python manage.py createsuperuser

6️⃣ Run the Development Server
python manage.py runserver


Visit http://127.0.0.1:8000/
 in your browser.

🧑‍💻 Author

Collins Mwangi Nyanchiri
📧 mwangicollins071@gmail.com

💻 GitHub Profile

🌟 Future Improvements

Add teacher-specific functionalities.

Add email notifications for course approvals.

Add real-time announcements and chat.

Add REST API with Django REST Framework (DRF).

📝 License

This project is open source and available under the MIT License
.
