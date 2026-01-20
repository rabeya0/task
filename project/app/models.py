from django.db import models
from django.contrib.auth.models import AbstractUser
from app.models import *


class Coustomuser(AbstractUser):
    USER_TYPE=[
        ('seeker','seeker'),
        ('recuiter','recuiter'),
    ]

    username = models.CharField(max_length=150, unique=True)
    user_type=models.CharField(choices=USER_TYPE,max_length=10,null=True)

    def __str__(self):
        return f'{self.username}--{self.user_type}'


class jobmodel(models.Model):
    title=models.CharField(max_length=100,null=True)
    job_creator=models.ForeignKey(Coustomuser,on_delete=models.CASCADE,null=True)
    company=models.CharField(max_length=100,null=True)
    location=models.CharField(max_length=100,null=True)
    salary=models.DecimalField(max_digits=10,decimal_places=2,null=True)
    description=models.TextField(null=True)
    created_at=models.TimeField(auto_now_add=True,null=True)

    def __str__(self):
        return self.title