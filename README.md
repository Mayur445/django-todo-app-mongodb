# 📝 Django To-Do App (MongoDB + MongoEngine)

A clean and minimal **Task Manager Web Application** built with **Django** and **MongoDB (via MongoEngine)**.  
This app helps users efficiently add, update, and delete daily tasks with a simple interface and smooth user experience.  
Each user’s tasks are stored securely in **MongoDB**, making it fast, scalable, and reliable.

---

## 🌟 Features

- 🧑‍💻 User Registration & Login  
- ✅ Add new tasks  
- ☑️ Mark tasks as completed or incomplete  
- ❌ Delete tasks  
- 🔒 Each user can only view their own tasks  
- ⚡ Data stored in MongoDB using MongoEngine  
- 🎨 Clean, responsive, and minimal design  

---

## ⚙️ Installation & Setup

Follow these steps to set up the project locally:

```bash
# 1️⃣ Clone this repository
git clone https://github.com/Mayur445/django-todo-app.git

# 2️⃣ Navigate to the project folder
cd django-todo-app

# 3️⃣ Create a virtual environment
python -m venv venv

# 4️⃣ Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 5️⃣ Install dependencies

pip install django mongoengine - #do this while in virtual environment 

# 6️⃣ Make sure MongoDB is running locally or on Atlas
# Default local URL → mongodb://localhost:27017/


#Inside your settings.py, add this snippet to connect Django with MongoDB:

from mongoengine import connect

connect(
    db='todo_db',  # Database name
    host='mongodb://localhost:27017/todo_db'  # MongoDB URI
)

#🚀 Run the Project

#Once setup is complete, run the development server:

python manage.py runserver

```

---

## 📸 Screenshots

### 🏠 Home Page
![Home Page](screenshots/home.png)

### 🔐 Login Page
![Login Page](screenshots/login.png)

### 🧾 Register Page
![Register Page](screenshots/register.png)

### ✅ Tasks Dashboard
![Tasks Page](screenshots/user.png)
