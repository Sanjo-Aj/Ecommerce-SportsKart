from django.db import models

# Create your models here.


class CategoryDb(models.Model):
    Category_name = models.CharField(max_length=100,blank=True,null=True)
    Description = models.CharField(max_length=100,blank=True,null=True)
    image = models.ImageField(upload_to="person_details", null=True, blank=True)

class ProductDb(models.Model):
    Category_Name = models.CharField(max_length=100,blank=True,null=True)
    Product_Name = models.CharField(max_length=100,blank=True,null=True)
    Price = models.IntegerField(null=True,blank=True)
    Short_Description = models.TextField(blank=True,null=True)
    Specifications = models.TextField(blank=True,null=True)
    Brand = models.CharField(max_length=100,blank=True,null=True)
    image1 = models.ImageField(upload_to="product images", null=True,blank=True)
    image2 = models.ImageField(upload_to="product images", null=True,blank=True)
    image3 = models.ImageField(upload_to="product images", null=True,blank=True)