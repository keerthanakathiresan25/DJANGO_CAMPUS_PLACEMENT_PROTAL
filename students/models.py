from django.db import models

# Create your models here.
class student(models.Model):
    student_name=models.CharField(max_length=20 , null=True)
    student_email=models.CharField(max_length=60 , null=True)
    student_skills=models.CharField(max_length=30 , null = True)
    student_cgpa=models.FloatField(default=18)
