from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import FollowersCount, LikePost, Post, Profile

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Profile
        fields = ['id', 'user', 'username', 'id_user', 'bio', 'profileimg', 'location']
        read_only_fields = ['user', 'id_user']


class PostSerializer(serializers.ModelSerializer):
    user = serializers.CharField(read_only=True)
    liked_by_user = serializers.SerializerMethodField()
    image = serializers.ImageField(required=False, allow_null=True)

    class Meta:
        model = Post
        fields = ['id', 'user', 'image', 'caption', 'created_at', 'no_of_likes', 'liked_by_user']
        read_only_fields = ['id', 'user', 'created_at', 'no_of_likes', 'liked_by_user']

    def get_liked_by_user(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return LikePost.objects.filter(post_id=str(obj.id), username=request.user.username).exists()
        return False

    def create(self, validated_data):
        request = self.context.get('request')
        validated_data['user'] = request.user.username
        return super().create(validated_data)


class LikePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = LikePost
        fields = ['id', 'post_id', 'username']
        read_only_fields = ['id', 'username']


class FollowSerializer(serializers.ModelSerializer):
    class Meta:
        model = FollowersCount
        fields = ['id', 'follower', 'user']
        read_only_fields = ['id', 'follower']
