from django.db import models

# Create your models here.

class User_registerDb(models.Model):
    Username = models.CharField(max_length=100,blank=True,null=True)
    Password = models.CharField(max_length=100,blank=True,null=True)
    Conf_Password = models.CharField(max_length=100,blank=True,null=True)
    email = models.EmailField(blank=True,null=True)