from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from .models import User, Task  # MongoEngine models


# 🏠 Home Page
def home(request):
    user_id = request.session.get('user_id')
    if user_id:
        return redirect('index')
    return render(request, 'todo/home.html')


# 📋 Dashboard
def index(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = User.objects(id=user_id).first()
    tasks = Task.objects(user=user).order_by('-created_at')

    return render(request, 'todo/index.html', {
        'tasks': tasks,
        'username': user.username if user else None
    })


# ➕ Add a new task
@csrf_exempt
def add_task(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = User.objects(id=user_id).first()

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()

        if not title:
            messages.error(request, "⚠️ Task title cannot be empty.")
        else:
            Task(user=user, title=title, description=description).save()
            messages.success(request, "✅ Task added successfully!")
        return redirect('index')

    return render(request, 'todo/add_task.html', {
        'username': user.username if user else None
    })


# 🔄 Toggle task completion
def update_task(request, task_id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = User.objects(id=user_id).first()
    task = Task.objects(id=task_id, user=user).first()
    if task:
        task.completed = not task.completed
        task.save()
        messages.success(request, f"🔄 '{task.title}' updated.")
    return redirect('index')


# ❌ Delete task
def delete_task(request, task_id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = User.objects(id=user_id).first()
    task = Task.objects(id=task_id, user=user).first()
    if task:
        task.delete()
        messages.success(request, "🗑 Task deleted successfully.")
    return redirect('index')


# 🧑‍💻 Register
@csrf_exempt
def register_user(request):
    if request.session.get('user_id'):
        return redirect('index')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if not username or not password or not confirm:
            messages.error(request, "⚠️ All fields are required.")
            return redirect('register')

        if password != confirm:
            messages.error(request, "❌ Passwords do not match.")
            return redirect('register')

        if User.objects(username=username).first():
            messages.error(request, "⚠️ Username already exists.")
            return redirect('register')

        User(username=username, password=password).save()
        messages.success(request, "✅ Account created successfully! Please log in.")
        return redirect('login')

    return render(request, 'todo/register.html')


# 🔐 Login
@csrf_exempt
def login_user(request):
    if request.session.get('user_id'):
        return redirect('index')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password')

        user = User.objects(username=username, password=password).first()
        if user:
            request.session['user_id'] = str(user.id)
            messages.success(request, f"👋 Welcome back, {username}!")
            return redirect('index')
        else:
            messages.error(request, "❌ Invalid username or password.")
            return redirect('login')

    return render(request, 'todo/login.html')


# 🚪 Logout
def logout_user(request):
    request.session.flush()
    messages.success(request, "👋 You’ve been logged out successfully.")
    return redirect('login')
