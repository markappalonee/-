from rest_framework import serializers

from photos.models import Photo

from .models import Cart, CartItem


class CartItemSerializer(serializers.ModelSerializer):
    photo_title = serializers.CharField(source='photo.title', read_only=True)
    price = serializers.DecimalField(source='photo.price', max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = CartItem
        fields = ('id', 'photo', 'photo_title', 'price', 'added_at')


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)

    class Meta:
        model = Cart
        fields = ('id', 'user', 'created_at', 'items')
        read_only_fields = ('id', 'user', 'created_at', 'items')


class AddCartItemSerializer(serializers.Serializer):
    photo_id = serializers.PrimaryKeyRelatedField(queryset=Photo.objects.all(), source='photo')
