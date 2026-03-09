import datetime

from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Student(models.Model):
    image = models.ImageField(upload_to='students/', null=True, blank=True)
    name = models.CharField(max_length=20)
    course = models.CharField(max_length=30)
    age = models.IntegerField()
    email = models.EmailField()
    gender = models.CharField(default='Gender',max_length=20)
    date = models.CharField(default='2026-02-26',max_length=20)



    def __str__(self):
       return self.name

class Exam(models.Model):
    name = models.CharField(max_length=20)
    exam_code = models.CharField(max_length=20)
    date = models.DateField()

    def __str__(self):
        return self.name

class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=25)
    amount = models.IntegerField()
    checkout_request_id = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=20, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.phone

