from django.contrib.auth.models import User
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.utils.timezone import now

# Choices
STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('processing', 'Processing'),
    ('shipped', 'Shipped'),
    ('delivered', 'Delivered'),
    ('cancelled', 'Cancelled'),
]

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        managed = False  # Django won't create or alter this table
        db_table = 'Category'  # Match exact MySQL table name

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, related_name="products", on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=20, unique=True, validators=[
        RegexValidator(regex='^[A-Z0-9]{6,20}$', message='SKU must be uppercase alphanumeric.')
    ])
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    image = models.ImageField(upload_to="products/", null=True, blank=True)
    available_quantity = models.PositiveIntegerField(default=0)
    tags = models.JSONField(default=list)  # list of tags

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # class Meta:
    #     managed = False  # Django won't create or alter this table
    #     db_table = 'Product'  # Match exact MySQL table name

    def __str__(self):
        return self.name


class Address(models.Model):
    user = models.ForeignKey(User, related_name="addresses", on_delete=models.CASCADE)
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    country = models.CharField(max_length=100)
    is_default = models.BooleanField(default=False)

    class Meta:
        managed = False  # Django won't create or alter this table
        db_table = 'Address'  # Match exact MySQL table name

    def __str__(self):
        return f"{self.address_line1}, {self.city}"


class Order(models.Model):
    user = models.ForeignKey(User, related_name="orders", on_delete=models.CASCADE)
    order_number = models.CharField(max_length=20, unique=True)
    address = models.ForeignKey(Address, on_delete=models.PROTECT)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    placed_at = models.DateTimeField(default=now)

    class Meta:
        managed = False  # Django won't create or alter this table
        db_table = 'Order'  # Match exact MySQL table name

    def __str__(self):
        return f"Order {self.order_number}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price_at_order = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False  # Django won't create or alter this table
        db_table = 'OrderItem'  # Match exact MySQL table name

    def __str__(self):
        return f"{self.product.name} x{self.quantity}"


class Review(models.Model):
    user = models.ForeignKey(User, related_name="reviews", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name="reviews", on_delete=models.CASCADE)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')  # one review per product per user
        managed = False  # Django won't create or alter this table
        db_table = 'Review'  # Match exact MySQL table name

    def __str__(self):
        return f"{self.user.username} - {self.product.name} ({self.rating})"
