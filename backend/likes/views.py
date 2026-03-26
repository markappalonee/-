from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from photos.models import Photo

from .models import Like


class ToggleLikeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        photo_id = request.data.get('photo_id')
        if not photo_id:
            return Response({'detail': 'photo_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            photo = Photo.objects.get(pk=photo_id)
        except Photo.DoesNotExist:
            return Response({'detail': 'Photo not found'}, status=status.HTTP_404_NOT_FOUND)

        like = Like.objects.filter(user=request.user, photo=photo).first()
        if like:
            like.delete()
            return Response({'liked': False}, status=status.HTTP_200_OK)

        Like.objects.create(user=request.user, photo=photo)
        return Response({'liked': True}, status=status.HTTP_201_CREATED)
