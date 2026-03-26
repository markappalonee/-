from django.urls import path

from .views import PurchasedPhotoListView

urlpatterns = [
    path('', PurchasedPhotoListView.as_view(), name='purchase-list'),
]
