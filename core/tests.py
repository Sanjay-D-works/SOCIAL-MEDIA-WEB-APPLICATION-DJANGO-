from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import FollowersCount, LikePost, Post, Profile

User = get_user_model()


class SocialMediaAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alice', email='alice@example.com', password='Pass1234!')
        self.other_user = User.objects.create_user(username='bob', email='bob@example.com', password='Pass1234!')
        self.profile = Profile.objects.create(user=self.user, id_user=self.user.id, bio='hello', location='NYC')
        self.other_profile = Profile.objects.create(user=self.other_user, id_user=self.other_user.id, bio='world', location='LA')
        self.client.force_authenticate(user=self.user)

    def test_signup_and_login_flow(self):
        self.client.logout()
        signup_response = self.client.post('/signup', {
            'username': 'charlie',
            'email': 'charlie@example.com',
            'password1': 'Pass1234!',
            'password2': 'Pass1234!',
        }, format='multipart', follow=True)
        self.assertEqual(signup_response.status_code, 200)
        self.assertTrue(User.objects.filter(username='charlie').exists())

        login_response = self.client.post('/signin', {
            'username': 'charlie',
            'password': 'Pass1234!'
        }, follow=True)
        self.assertEqual(login_response.status_code, 200)

    def test_post_list_and_create(self):
        list_response = self.client.get('/api/posts/')
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertTrue('results' in list_response.json())

        create_response = self.client.post('/api/posts/', {
            'caption': 'A new post',
        }, format='multipart')
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Post.objects.filter(caption='A new post').exists())

    def test_post_creation_requires_authentication(self):
        self.client.logout()
        response = self.client.post('/api/posts/', {'caption': 'Anonymous'}, format='multipart')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_like_toggle_is_idempotent(self):
        post = Post.objects.create(user='alice', caption='Test post', image='post_images/test.jpg')

        first_like = self.client.post(f'/api/posts/{post.id}/toggle-like/')
        self.assertEqual(first_like.status_code, status.HTTP_200_OK)
        self.assertEqual(first_like.json()['likes'], 1)
        self.assertTrue(LikePost.objects.filter(post_id=str(post.id), username='alice').exists())

        second_like = self.client.post(f'/api/posts/{post.id}/toggle-like/')
        self.assertEqual(second_like.status_code, status.HTTP_200_OK)
        self.assertEqual(second_like.json()['likes'], 0)
        self.assertFalse(LikePost.objects.filter(post_id=str(post.id), username='alice').exists())

    def test_like_toggle_requires_authentication(self):
        self.client.logout()
        post = Post.objects.create(user='alice', caption='Visible post', image='post_images/test.jpg')
        response = self.client.post(f'/api/posts/{post.id}/toggle-like/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_follow_toggle_and_visibility(self):
        response = self.client.post('/api/follow/toggle/', {'username': 'bob'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(FollowersCount.objects.filter(follower='alice', user='bob').exists())

        response2 = self.client.post('/api/follow/toggle/', {'username': 'bob'}, format='json')
        self.assertEqual(response2.status_code, status.HTTP_200_OK)
        self.assertFalse(FollowersCount.objects.filter(follower='alice', user='bob').exists())

    def test_follow_toggle_rejects_self_follow(self):
        response = self.client.post('/api/follow/toggle/', {'username': 'alice'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_profile_list_and_detail(self):
        list_response = self.client.get('/api/profiles/')
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(list_response.json()['results']), 2)

        detail_response = self.client.get(f'/api/profiles/{self.profile.id}/')
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_response.json()['username'], 'alice')

    def test_profile_requires_authentication_when_not_logged_in(self):
        self.client.logout()
        response = self.client.get('/api/profiles/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_like_list_for_user(self):
        post = Post.objects.create(user='alice', caption='liked-by-user', image='post_images/test.jpg')
        LikePost.objects.create(post_id=str(post.id), username='alice')

        response = self.client.get('/api/likes/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 1)
