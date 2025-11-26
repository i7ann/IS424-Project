from django.db import models
from django.conf import settings
# Create your models here.

class User(models.Model):
    username = models.CharField(unique=True)
    password = models.CharField()
    email = models.EmailField()
    def __str__(self):
        return self.username
    
class Product(models.Model):
    name = models.CharField(unique=True)
    description = models.CharField()
    price = models.FloatField()
    image = models.CharField()

class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='users')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='ordered_products')
    amount = models.PositiveIntegerField(default=1)
    
class Basket(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='user_cart')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='products')
    amount = models.PositiveIntegerField(default=1)