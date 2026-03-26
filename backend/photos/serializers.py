from rest_framework import serializers

from orders.models import PurchasedPhoto

from .models import Category, Photo


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'slug', 'description', 'created_at')


class PhotoSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        source='category', queryset=Category.objects.all(), write_only=True, required=False
    )
    image_url = serializers.SerializerMethodField()
    has_purchased = serializers.SerializerMethodField()

    class Meta:
        model = Photo
        fields = (
            'id',
            'title',
            'description',
            'price',
            'image_url',
            'category',
            'category_id',
            'created_at',
            'likes_count',
            'has_purchased',
        )

    def get_image_url(self, obj):
        request = self.context.get('request')
        user = request.user if request else None
        purchased = bool(user and user.is_authenticated and PurchasedPhoto.objects.filter(user=user, photo=obj).exists())
        target = obj.image.url if purchased else (obj.preview_image.url if obj.preview_image else None)
        if not target:
            return None
        return request.build_absolute_uri(target) if request else target

    def get_has_purchased(self, obj):
        request = self.context.get('request')
        user = request.user if request else None
        return bool(user and user.is_authenticated and PurchasedPhoto.objects.filter(user=user, photo=obj).exists())
