from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Cart, CartItem
from .serializers import AddCartItemSerializer, CartSerializer


class CartDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return Response(CartSerializer(cart).data)


class AddToCartView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = AddCartItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        cart, _ = Cart.objects.get_or_create(user=request.user)
        photo = serializer.validated_data['photo']

        _, created = CartItem.objects.get_or_create(cart=cart, photo=photo)
        if not created:
            return Response({'detail': 'Фото уже есть в корзине.'}, status=status.HTTP_200_OK)

        return Response({'detail': 'Фото добавлено в корзину.'}, status=status.HTTP_201_CREATED)


class RemoveFromCartView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, id):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        deleted_count, _ = CartItem.objects.filter(cart=cart, photo_id=id).delete()
        if deleted_count == 0:
            return Response({'detail': 'Фото не найдено в корзине.'}, status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)
