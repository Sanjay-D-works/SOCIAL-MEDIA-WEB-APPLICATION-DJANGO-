from django.contrib.auth import get_user_model
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import FollowersCount, LikePost, Post, Profile
from .serializers import FollowSerializer, LikePostSerializer, PostSerializer, ProfileSerializer, UserSerializer

User = get_user_model()


class UserProfileViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Profile.objects.select_related('user').order_by('id').all()
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'], url_path='me')
    def me(self, request):
        profile = Profile.objects.select_related('user').get(user=request.user)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.order_by('-created_at').all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        if self.action == 'list':
            qs = qs.select_related('user')
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user.username)

    @action(detail=True, methods=['post'], url_path='toggle-like')
    def toggle_like(self, request, pk=None):
        post = self.get_object()
        username = request.user.username
        existing = LikePost.objects.filter(post_id=str(post.id), username=username).first()

        if existing:
            existing.delete()
            post.no_of_likes = max(post.no_of_likes - 1, 0)
            post.save(update_fields=['no_of_likes'])
            return Response({'liked': False, 'likes': post.no_of_likes}, status=status.HTTP_200_OK)

        LikePost.objects.create(post_id=str(post.id), username=username)
        post.no_of_likes += 1
        post.save(update_fields=['no_of_likes'])
        return Response({'liked': True, 'likes': post.no_of_likes}, status=status.HTTP_200_OK)


class LikeViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        likes = LikePost.objects.filter(username=request.user.username)
        serializer = LikePostSerializer(likes, many=True)
        return Response(serializer.data)


class FollowViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        followed = FollowersCount.objects.filter(follower=request.user.username)
        serializer = FollowSerializer(followed, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'], url_path='toggle')
    def toggle_follow(self, request):
        target_username = request.data.get('username')
        if not target_username:
            return Response({'detail': 'username is required'}, status=status.HTTP_400_BAD_REQUEST)
        if target_username == request.user.username:
            return Response({'detail': 'You cannot follow yourself.'}, status=status.HTTP_400_BAD_REQUEST)

        relation = FollowersCount.objects.filter(follower=request.user.username, user=target_username).first()
        if relation:
            relation.delete()
            return Response({'following': False, 'username': target_username}, status=status.HTTP_200_OK)

        FollowersCount.objects.create(follower=request.user.username, user=target_username)
        return Response({'following': True, 'username': target_username}, status=status.HTTP_200_OK)
