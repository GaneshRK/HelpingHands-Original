from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    name = models.CharField(max_length=150)
    dob = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.username

from django.contrib.auth.forms import AuthenticationForm

class LoginForm(AuthenticationForm):
    pass