from django.contrib import admin

# Register your models here.
from .models import Cart, CustomUser, CartItem, OrderItem, Order
admin.site.register(CustomUser)
admin.site.register(CartItem)
admin.site.register(OrderItem)
admin.site.register(Order)
admin.site.register(Cart)