from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class College(models.Model):
    name=models.CharField(max_length=200)
    location=models.CharField(max_length=200)

    def __str__(self):
      return self.name


class Student(models.Model):
   
    name=models.CharField(max_length=200)
    email=models.EmailField()
    course=models.CharField(max_length=200)
    age=models.IntegerField()
    college=models.ForeignKey(College,on_delete=models.CASCADE)
    def __str__(self):
        return self.name
