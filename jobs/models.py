from django.db import models

# Create your models here.
class job(models.Model):
    job_title=models.CharField(max_length=20 , null=True)
    job_salary=models.FloatField(default=0)
    job_type=models.CharField(max_length=30 , null = True)

