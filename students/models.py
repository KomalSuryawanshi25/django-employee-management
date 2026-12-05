from django.db import models

# Create your models here.
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    joining_date = models.DateField()
    status = models.CharField(max_length=20, default="Active")

    def __str__(self):
        return self.name