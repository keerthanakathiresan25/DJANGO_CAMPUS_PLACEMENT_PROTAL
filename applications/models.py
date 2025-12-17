from django.db import models

# Create your models here.
class application(models.Model):
    application_status=models.CharField(max_length=20 , null=True)
    application_remarks=models.CharField(max_length= 20 , null=True)
   