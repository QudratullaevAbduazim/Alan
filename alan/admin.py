from django.contrib import admin

# Register your models here.
from .models import Category, Product, ProductImage, ProductExtraInfo
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductExtraInfo)
admin.site.register(ProductImage)