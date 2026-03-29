from django.db import models

# Create your models here.

class Contactbook(models.Model):
    id = models.AutoField(primary_key=True)
    name=models.CharField(max_length=50)
    phone=models.BigIntegerField()

    def __str__(self):
        return self.name