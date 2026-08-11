from django.db import models

# Create your models here.
class Employees(models.Model):
    emp_id = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name