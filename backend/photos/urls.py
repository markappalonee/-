from django.urls import path

from .views import PhotoByCategoryView, PhotoDetailView, PhotoDownloadView, PhotoLikeView, PhotoListView

urlpatterns = [
    path('', PhotoListView.as_view(), name='photo-list'),
    path('/<int:pk>', PhotoDetailView.as_view(), name='photo-detail'),
    path('/category/<slug:slug>', PhotoByCategoryView.as_view(), name='photo-by-category'),
    path('/<int:pk>/like', PhotoLikeView.as_view(), name='photo-like'),
    path('/<int:pk>/download', PhotoDownloadView.as_view(), name='photo-download'),
]
