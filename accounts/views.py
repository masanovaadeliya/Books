from urllib import request

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Определяет представление для входа пользователя
def sign_in_view(request):
    # Проверяет, был ли запрос методом POST (отправлена форма входа)
    if request.method == 'POST':
        # Получает значение имени пользователя из данных формы
        username_html = request.POST.get('username_html')
        # Получает значение пароля из данных формы
        password_html = request.POST.get('password_html')

        # Проверяет, заполнены ли оба поля (если нет, сообщает об ошибке и перенаправляет на форму входа)
        if not username_html or not password_html:
            messages.info(request, "Пожалуйста, заполните все поля.")
            return redirect('sign_in')
        
        # Пытается аутентифицировать пользователя по введённым имени и паролю
        user = authenticate(request, username=username_html, password=password_html)
        
        # Если пользователь не найден, сообщает об ошибке и возвращает на форму входа
        if user is None:
            messages.info(request, "Неверное имя пользователя или пароль.")
            return redirect('sign_in')
        else:
            # Если аутентификация успешна, выполняет вход пользователя
            login(request, user)
            # Перенаправляет пользователя на главную страницу
            return redirect('home_page')
    else:
        # Если запрос не POST (например, GET) — отображает страницу входа (login.html)
        return render(request, 'login.html')
    
# Определяет представление для выхода пользователя
def sign_out_view(request):
    # Выходит из аккаунта пользователя
    logout(request)
    # Перенаправляет пользователя на страницу входа
    return redirect('sign_in')\
    

def sign_up_view(request):
    if request.method == 'POST':
        username_html = request.POST.get('username_html')
        password_html = request.POST.get('password_html')
        password_confirm_html = request.POST.get('password_confirm_html')
        email_html = request.POST.get('email_html')
        first_name_html = request.POST.get('first_name_html')
        last_name_html = request.POST.get('last_name_html')

        if not username_html or not password_html or \
            not password_confirm_html or not email_html or \
                not first_name_html or not last_name_html:
            messages.info(request, "Пожалуйста, заполните все поля.")
            return redirect('sign_up')

        if User.objects.filter(username=username_html).exists():
            messages.info(request, "Пользователь с таким именем уже существует.")
            return redirect('sign_up')

        if User.objects.filter(email=email_html).exists():
            messages.info(request, "Пользователь с таким email уже существует.")
            return redirect('sign_up')

        if password_html != password_confirm_html:
            messages.info(request, "Пароли не совпадают.")
            return redirect('sign_up')
        

        user = User.objects.create_user(
            username=username_html,
            password=password_html,
            email=email_html,
            first_name=first_name_html,
            last_name=last_name_html
        )
        return redirect('sign_in')
    else:
        return render(request, 'register.html')
    

# render - отображает страницу
# redirect - перенаправляет на другую страницу
# authenticate - аутентифицирует пользователя
# login - логинит пользователя
# logout - выходит из аккаунта
# messages - отображает сообщения
# login_required - проверяет, авторизован ли пользователь



