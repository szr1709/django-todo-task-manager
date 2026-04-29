from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUserInfoModel(AbstractUser):
    full_name = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f'{self.full_name}'
    
class TaskModel(models.Model):
    STATUS =[
        ('Pending', 'Pending'),
        ('InProgress', 'InProgress'),
        ('Completed', 'Completed'),
        ('Canceled' , 'Canceled'),
    ]

    title = models.CharField(max_length=100, null=True)
    descriptiom = models.TextField(max_length=100, null=True)
    status = models.CharField(choices=STATUS ,   max_length=20, null=True)
    due_data = models.DateField(null=True)
    created_at = models.DateField(auto_now_add= True, null=True)
    updated_at = models.DateField(auto_now= True, null=True)

    def __str__(self):
        return f'{self.title}'
    