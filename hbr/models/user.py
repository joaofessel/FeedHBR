from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    
    name = models.CharField(max_length=120)

    email = models.EmailField(unique=True)
    
    telephone = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        unique=True
    )
    
    def __str__(self):
        return f"Usuario(id:{self.id}, nome: {self.name})"


    