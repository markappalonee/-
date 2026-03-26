from django.urls import path

from .views import AddToCartView, CartDetailView, RemoveFromCartView

urlpatterns = [
    path('', CartDetailView.as_view(), name='cart-detail'),
    path('/add', AddToCartView.as_view(), name='cart-add-item'),
    path('/remove/<int:id>', RemoveFromCartView.as_view(), name='cart-remove-item'),
]
