from django.db import models

# Create your models here.
class Category(models.Model):
    category_name=models.CharField(default='',max_length=30)
    subcategory_name = models.CharField(default='', max_length=30)


class Subcategory(models.Model):
    subcategory_name=models.CharField(default='',max_length=30)




