from django.db import models

# Create your models here.
class Products(models.Model):
    product_name=models.CharField(max_length=55)
    description=models.CharField(max_length=100)
    price=models.IntegerField()
    stock=models.IntegerField()
    created_on=models.DateTimeField()
    modified_on=models.DateTimeField()

