from django.contrib import admin
from .models import User, Product, Ordered_Product
# Register your models here.

admin.site.register(User)
admin.site.register(Product)
admin.site.register(Ordered_Product)