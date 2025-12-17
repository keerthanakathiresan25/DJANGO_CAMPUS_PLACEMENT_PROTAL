from django.db import models

# Create your models here.
# Create your models here.
class company(models.Model):
    company_name=models.CharField(max_length=20 , null=True)
    company_location=models.CharField(max_length=40 , null =True)
    company_website=models.CharField(max_length=30 , null = True)

