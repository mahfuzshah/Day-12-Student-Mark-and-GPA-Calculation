from django.db import models

class StudentModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    roll=models.IntegerField(unique=True, null=True)
    english=models.CharField(max_length=100, null=True)
    bangla=models.CharField(max_length=100, null=True)
    computer=models.CharField(max_length=100, null=True)
    python=models.CharField(max_length=100, null=True)
