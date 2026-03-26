from django.db.models import QuerySet
from django.http import FileResponse, Http404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from likes.models import Like
from orders.models import PurchasedPhoto

from .models import Category, Photo
from .serializers import CategorySerializer, PhotoSerializer


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None


class CategoryDetailView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'


class PhotoListView(generics.ListAPIView):
    serializer_class = PhotoSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self) -> QuerySet:
        queryset = Photo.objects.select_related('category').all()

        category_slug = self.request.query_params.get('category')
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')

        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        sort = self.request.query_params.get('sort')
        sort_map = {
            'price': 'price',
            '-price': '-price',
            'likes': '-likes_count',
            'new': '-created_at',
        }
        return queryset.order_by(sort_map.get(sort, '-created_at'))


class PhotoByCategoryView(PhotoListView):
    def get_queryset(self) -> QuerySet:
        queryset = super().get_queryset()
        return queryset.filter(category__slug=self.kwargs['slug'])


class PhotoDetailView(generics.RetrieveAPIView):
    queryset = Photo.objects.select_related('category').all()
    serializer_class = PhotoSerializer
    permission_classes = [permissions.AllowAny]


class PhotoLikeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            photo = Photo.objects.get(pk=pk)
        except Photo.DoesNotExist:
            return Response({'detail': 'Фото не найдено.'}, status=status.HTTP_404_NOT_FOUND)

        like, created = Like.objects.get_or_create(user=request.user, photo=photo)
        if created:
            return Response({'liked': True}, status=status.HTTP_201_CREATED)
        return Response({'liked': True, 'detail': 'Лайк уже поставлен.'}, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        deleted_count, _ = Like.objects.filter(user=request.user, photo_id=pk).delete()
        if deleted_count == 0:
            return Response({'detail': 'Лайк не найден.'}, status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)


class PhotoDownloadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk):
        try:
            photo = Photo.objects.get(pk=pk)
        except Photo.DoesNotExist as exc:
            raise Http404('Фото не найдено') from exc

        purchased = PurchasedPhoto.objects.filter(user=request.user, photo=photo).exists()
        if not purchased and not request.user.is_staff:
            return Response({'detail': 'Сначала купите фото.'}, status=status.HTTP_403_FORBIDDEN)

        if not photo.image:
            raise Http404('Оригинал файла отсутствует')

        return FileResponse(photo.image.open('rb'), as_attachment=True, filename=photo.image.name.split('/')[-1])
