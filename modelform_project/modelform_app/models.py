from django.db import models

# Create your models here.
class Student(models.Model):
    FirstName=models.CharField(max_length=50)
    LasttName=models.CharField(max_length=50)
    Address=models.TextField()
    MobileNo=models.BigIntegerField()
    Branch=models.CharField(max_length=50)