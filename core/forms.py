from django import forms

class LoginForm(forms.Form):
    username = forms.CharField(
        label="Username",
        max_length=150
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput
    )

class RegisterForm(forms.Form):
   first_name = forms.CharField(label="first name" , max_length=100)

   last_name = forms.CharField(label="last name" , max_length=100)

   email = forms.EmailField(label="Email")

class RegistrationForm(forms.Form):

    first_name = forms.CharField(
        label="First Name",
        max_length=100,
        required=True
    )

    last_name = forms.CharField(
        label="Last Name",
        max_length=100,
        required=True
    )

    email = forms.EmailField(
        label="Email",
        max_length=254,
        required=True
    )