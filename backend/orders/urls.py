from django.urls import path

from .views import OrderCreateView, OrderPayView

urlpatterns = [
    path('/create', OrderCreateView.as_view(), name='order-create'),
    path('/<int:id>/pay', OrderPayView.as_view(), name='order-pay'),
]
