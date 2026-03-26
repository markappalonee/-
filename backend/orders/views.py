from django.db import transaction
from django.db.models import Sum
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from cart.models import Cart, CartItem

from .models import Order, OrderItem, PurchasedPhoto
from .serializers import OrderSerializer, PurchasedPhotoSerializer


class OrderCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        cart_items = CartItem.objects.select_related('photo').filter(cart=cart)

        if not cart_items.exists():
            return Response({'detail': 'Корзина пустая.'}, status=status.HTTP_400_BAD_REQUEST)

        total_price = cart_items.aggregate(total=Sum('photo__price'))['total'] or 0
        order = Order.objects.create(user=request.user, status=Order.STATUS_PENDING, total_price=total_price)

        order_items = [OrderItem(order=order, photo=item.photo, price=item.photo.price) for item in cart_items]
        OrderItem.objects.bulk_create(order_items)

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


class OrderPayView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @transaction.atomic
    def post(self, request, id):
        try:
            order = Order.objects.prefetch_related('items__photo').get(id=id, user=request.user)
        except Order.DoesNotExist:
            return Response({'detail': 'Заказ не найден.'}, status=status.HTTP_404_NOT_FOUND)

        if order.status == Order.STATUS_PAID:
            return Response({'detail': 'Заказ уже оплачен.'}, status=status.HTTP_200_OK)

        order.status = Order.STATUS_PAID
        order.save(update_fields=['status'])

        for item in order.items.all():
            PurchasedPhoto.objects.get_or_create(user=request.user, photo=item.photo)

        cart, _ = Cart.objects.get_or_create(user=request.user)
        CartItem.objects.filter(cart=cart).delete()

        return Response({'detail': 'Оплата прошла успешно (тестовый режим).', 'order': OrderSerializer(order).data})


class PurchasedPhotoListView(generics.ListAPIView):
    serializer_class = PurchasedPhotoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return PurchasedPhoto.objects.filter(user=self.request.user).select_related('photo')
