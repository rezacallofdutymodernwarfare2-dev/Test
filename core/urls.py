from django.urls import path

from core.views import *

urlpatterns = [
    path('', home, name='home'),
    path("login/", login_view, name="login"),
    path('users/', users_view, name="users"),
    path('registration/',register_view, name="registration"),
    path('file/', file_view, name="file"),
    path('http/', http_view, name="http"),
    path('receive-user/', receive_user, name="receive_user"),
    path('create-user/' , create_user , name="create_user")
    ]
