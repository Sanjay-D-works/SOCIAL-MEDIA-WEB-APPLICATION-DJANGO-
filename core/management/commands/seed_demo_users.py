from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils.crypto import get_random_string
from core.models import Profile, Post, FollowersCount, LikePost

User = get_user_model()

class Command(BaseCommand):
    help = 'Create demo users, profiles, posts, followers, likes for live project demonstration.'

    def handle(self, *args, **kwargs):
        # Clear demo data safely
        LikePost.objects.all().delete()
        FollowersCount.objects.all().delete()
        Post.objects.all().delete()
        Profile.objects.all().delete()
        User.objects.filter(username__startswith='demo_').delete()

        demo_users = []
        for i in range(1, 41):
            username = f'demo_{i}'
            email = f'{username}@example.com'
            password = 'Demo@1234'
            user = User.objects.create_user(username=username, email=email, password=password)
            Profile.objects.create(
                user=user,
                id_user=user.id,
                bio=f'Hello! I am demo user {i}. Building a social networking app in Django.',
                location=f'City {i % 10}',
                profileimg='blank-profile-picture.png'
            )
            demo_users.append(user)
            self.stdout.write(self.style.SUCCESS(f'Created {username}'))

        # Create posts for first 20 users
        for i, user in enumerate(demo_users[:20], start=1):
            Post.objects.create(
                user=user.username,
                image='post_images/sample.jpg',
                caption=f'Demo post {i}: Learning Django, building APIs, and improving UI design.',
            )

        # Create follows
        for i, user in enumerate(demo_users):
            if i == 0:
                continue
            if i % 3 == 0:
                FollowersCount.objects.create(follower=user.username, user=demo_users[0].username)

        # Create likes on selected posts
        posts = list(Post.objects.all())
        for index, post in enumerate(posts[:10]):
            for user in demo_users[:5]:
                LikePost.objects.get_or_create(post_id=str(post.id), username=user.username)

        self.stdout.write(self.style.SUCCESS('Demo data seeded successfully.'))
        self.stdout.write(self.style.WARNING('Login credentials: demo_1 to demo_40 with password Demo@1234'))
