from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from cart.views import AddToCartView, CartDetailView, RemoveFromCartView
from orders.views import OrderCreateView, OrderPayView, PurchasedPhotoListView
from photos.views import (
    CategoryDetailView,
    CategoryListView,
    PhotoByCategoryView,
    PhotoDetailView,
    PhotoDownloadView,
    PhotoLikeView,
    PhotoListView,
)
from users.views import LoginView, RegisterView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/register', RegisterView.as_view(), name='register'),
    path('api/auth/login', LoginView.as_view(), name='login'),
    path('api/auth/refresh', TokenRefreshView.as_view(), name='token_refresh'),

    path('api/categories', CategoryListView.as_view(), name='category-list'),
    path('api/categories/<slug:slug>', CategoryDetailView.as_view(), name='category-detail'),

    path('api/photos', PhotoListView.as_view(), name='photo-list'),
    path('api/photos/<int:pk>', PhotoDetailView.as_view(), name='photo-detail'),
    path('api/photos/category/<slug:slug>', PhotoByCategoryView.as_view(), name='photo-by-category'),
    path('api/photos/<int:pk>/like', PhotoLikeView.as_view(), name='photo-like'),
    path('api/photos/<int:pk>/download', PhotoDownloadView.as_view(), name='photo-download'),

    path('api/cart', CartDetailView.as_view(), name='cart-detail'),
    path('api/cart/add', AddToCartView.as_view(), name='cart-add-item'),
    path('api/cart/remove/<int:id>', RemoveFromCartView.as_view(), name='cart-remove-item'),

    path('api/orders/create', OrderCreateView.as_view(), name='order-create'),
    path('api/orders/<int:id>/pay', OrderPayView.as_view(), name='order-pay'),

    path('api/purchases', PurchasedPhotoListView.as_view(), name='purchase-list'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
