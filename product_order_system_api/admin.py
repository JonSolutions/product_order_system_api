
from django.contrib import admin

from product_order_system_api.models import Product, Order, Category, OrderItem, Address, Review

# Register your models here.

admin.site.register(Product)
admin.site.register(Order)
admin.site.register(Category)
admin.site.register(OrderItem)
admin.site.register(Address)
admin.site.register(Review)
