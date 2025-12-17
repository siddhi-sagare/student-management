from django.db import models

# Create your models here.

class Student(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    std=models.IntegerField()
    phone=models.CharField(max_length=15)
    address=models.CharField(max_length=200)
    

    