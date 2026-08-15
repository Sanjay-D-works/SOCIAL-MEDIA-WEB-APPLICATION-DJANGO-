from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views
from .api_views import FollowViewSet, LikeViewSet, PostViewSet, UserProfileViewSet

router = DefaultRouter()
router.register(r'api/posts', PostViewSet, basename='post')
router.register(r'api/profiles', UserProfileViewSet, basename='profile')
router.register(r'api/follow', FollowViewSet, basename='follow')
router.register(r'api/likes', LikeViewSet, basename='likes')

urlpatterns = [
    path('', views.index, name='index'),
    path('settings', views.settings, name='settings'),
    path('upload', views.upload, name='upload'),
    path('follow', views.follow, name='follow'),
    path('search', views.search, name='search'),
    path('profile/<str:pk>', views.profile, name='profile'),
    path('like-post', views.like_post, name='like-post'),
    path('signup', views.signup, name='signup'),
    path('signin', views.signin, name='signin'),
    path('logout', views.logout, name='logout'),
    path('', include(router.urls)),
]
