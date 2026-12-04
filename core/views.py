from django.shortcuts import render
from core.forms import *
from django.contrib.auth import authenticate,login
from django.db import connection , IntegrityError , transaction
from django import forms
from django.http import HttpResponse,FileResponse,JsonResponse
import json
from io import BytesIO
from django.views.decorators.csrf import csrf_exempt
from core.models import *

# Create your views here.

def home(request):
    return render(request, 'core/home.html')

def login_view(request):
    message = ""

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)
                message = "ورود موفقیت‌آمیز بود"
            else:
                message = "نام کاربری یا رمز عبور اشتباه است"
    else:
        form = LoginForm()

    return render(request, "core/login.html", {
        "form": form,
        "message": message
    })

def users_view(request):

    with connection.cursor() as cursor:

        cursor.execute("SELECT * FROM users")

        users = cursor.fetchall()

    return render(request, 'core/users.html', {
        'users': users
    })

def register_view(request):
    with connection.cursor() as cursor:
        cursor.execute("""CREATE TABLE IF NOT EXISTS registrations ( id INTEGER PRIMARY KEY  AUTOINCREMENT , 
        first_name VARCHAR(100)NOT NULL ,
        last_name VARCHAR(100) NOT NULL ,
        email VARCHAR(250) NOT NULL UNIQUE,
        )
        """
        )

    message=""    

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            first_name = form.cleaned_data["first_name"]

            last_name = form.cleaned_data["last_name"]

            email = form.cleaned_data["email"]

            try:
                with connection.cursor() as cursor:


                    cursor.execute("""

                    INSERT INTO registrations
                    (first_name, last_name, email)
                    VALUES (%s, %s, %s)
                    """, [first_name, last_name, email])

                    message = "User registered successfully!"

            except IntegrityError:
                message = "This email already exists!"

                form = RegisterForm()

        else:form = RegisterForm

        return render(request , "core/register.html" , {"form": form ,
                                                       "message": message})

def registration_view(request):

    message = ""

    if request.method == "POST":

        form = RegistrationForm(request.POST)

        if form.is_valid():

            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']

            try:

                with transaction.atomic():

                    with connection.cursor() as cursor:

                        cursor.execute("""
                            INSERT INTO registrations
                            (first_name, last_name, email)
                            VALUES (%s, %s, %s)
                        """, [first_name, last_name, email])

                message = "User registered successfully!"
                form = RegistrationForm()

            except IntegrityError:

                form.add_error(
                    'email',
                    'This email already exists!'
                )

    else:
        form = RegistrationForm()

    return render(
        request,
        'core/registration.html',
        {
            'form': form,
            'message': message
        }
    )

def file_view(request):

    file_content = """
    Hello!
    This file is returned from Django.
    """

    file = BytesIO(file_content.encode('utf-8'))

    return FileResponse(
        file,
        as_attachment=True,
        filename='test.txt'
    )


#Query Parames
def http_view(request):

    name = request.GET.get('name')
    age = request.GET.get('age')

    print("Name:", name)
    print("Age:", age)

    response = f"Name: {name}, Age: {age}"

    return HttpResponse(response)

@csrf_exempt
def receive_user(request):

    if request.method == 'POST':

        body = request.body

        data = json.loads(body)

        first_name = data.get('first_name')
        last_name = data.get('last_name')
        email = data.get('email')

        print("First Name:", first_name)
        print("Last Name:", last_name)
        print("Email:", email)

        print("Complete Data:", data)

        return JsonResponse({
            'status': 'success',
            'message': 'User data received successfully!',
            'user': data
        }, status=200)

    return JsonResponse({
        'status': 'error',
        'message': 'Only POST method is allowed!'
    }, status=405)

@csrf_exempt
def create_user(request):

    if request.method != 'POST':
        return JsonResponse({
            'message': 'Only POST method allowed'
        }, status=405)

    try:
        data = json.loads(request.body)

        user = User.objects.create(
            username=data['username'],
            email=data['email'],
            age=int(data['age']),
            city=data['city']
        )

        return JsonResponse({
            'message': 'User created successfully',
            'user_id': user.id,
            'username': user.username,
            'email': user.email,
            'age': user.age,
            'city': user.city
        }, status=201)

    except (KeyError, ValueError, TypeError):
        return JsonResponse({
            'message': 'Invalid or missing data'
        }, status=400)

    except json.JSONDecodeError:
        return JsonResponse({
            'message': 'Invalid JSON'
        }, status=400)