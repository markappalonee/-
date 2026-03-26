from rest_framework import serializers

from .models import Order, OrderItem, PurchasedPhoto


class OrderItemSerializer(serializers.ModelSerializer):
    photo_title = serializers.CharField(source='photo.title', read_only=True)

    class Meta:
        model = OrderItem
        fields = ('id', 'photo', 'photo_title', 'price')


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ('id', 'user', 'status', 'total_price', 'created_at', 'items')
        read_only_fields = ('id', 'user', 'status', 'total_price', 'created_at', 'items')


class PurchasedPhotoSerializer(serializers.ModelSerializer):
    photo_title = serializers.CharField(source='photo.title', read_only=True)

    class Meta:
        model = PurchasedPhoto
        fields = ('id', 'photo', 'photo_title', 'purchased_at')
