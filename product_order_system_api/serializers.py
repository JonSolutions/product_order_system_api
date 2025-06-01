from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Product, Category, Address, Order, OrderItem, Review


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(queryset= Category.objects.all(),source='category', write_only=True)
    class Meta:
        model = Product
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class AddressSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_ = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True)

    class Meta:
        model = Address
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_ = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True)

    class Meta:
        model = Order
        fields = '__all__'


class OrderItemSerializer(serializers.ModelSerializer):
    order = UserSerializer(read_only=True)
    order_ = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='order', write_only=True)

    product = UserSerializer(read_only=True)
    product_ = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='product', write_only=True)

    class Meta:
        model = OrderItem
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    order = UserSerializer(read_only=True)
    order_ = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='order', write_only=True)

    product = UserSerializer(read_only=True)
    product_ = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='product', write_only=True)

    class Meta:
        model = Review
        fields = '__all__'