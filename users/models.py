# models.py
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    first_name = None  
    last_name = None   
    class Sex(models.IntegerChoices):
        MALE = 1, 'Чоловік'
        FEMALE = 2, 'Жінка'

    email = models.EmailField(unique=True)
    telegram = models.CharField(max_length=100, blank=True)
    sex = models.IntegerField(choices=Sex.choices, blank=True, null=True)


    def __str__(self):
        return self.username
