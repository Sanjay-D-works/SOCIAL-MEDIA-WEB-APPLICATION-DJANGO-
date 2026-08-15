from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import FollowersCount, Post, Profile, LikePost
from itertools import chain
import random

# Create your views here.
@login_required(login_url="signin")
def index(request):
    # OPTIMIZED: select_related avoids N+1 on Profile->User FK
    user_object = User.objects.get(username=request.user.username)
    user_profile = Profile.objects.select_related('user').get(user=user_object)

    # OPTIMIZED: Fetch all followed usernames in 1 query
    user_following = FollowersCount.objects.filter(
        follower=request.user.username
    ).values_list('user', flat=True)

    # OPTIMIZED: Get all feed posts in 1 query with IN clause instead of N queries
    feed_list = Post.objects.filter(user__in=list(user_following)).order_by('-created_at')

    # OPTIMIZED: user suggestion - fetch all users at once
    all_usernames = set(User.objects.values_list('username', flat=True))
    following_set = set(user_following)
    current_user_set = {request.user.username}

    suggestion_usernames = [u for u in all_usernames if u not in following_set and u not in current_user_set]
    random.shuffle(suggestion_usernames)

    # OPTIMIZED: Batch fetch profiles with select_related instead of N queries per profile
    suggestion_username_profile_list = list(
        Profile.objects.filter(
            user__username__in=suggestion_usernames[:20]
        ).select_related('user')
    )[:8]

    return render(request, "index.html", {'user_profile':user_profile, 'posts':feed_list, 'suggestion_username_profile_list':suggestion_username_profile_list})

@login_required(login_url="signin")
def upload(request):

    if request.method == 'POST':
        user = request.user.username
        image = request.FILES.get('image_upload')
        caption = request.POST['caption']

        new_post = Post.objects.create(user=user, image=image, caption=caption)
        new_post.save()
        
        return redirect('/')
    else:
        return redirect('/')
    
    return HttpResponse('<h1>Upload Views</h1>')

@login_required(login_url='signin')
def search(request):
    # OPTIMIZED: select_related avoids N+1
    user_object = User.objects.get(username=request.user.username)
    user_profile = Profile.objects.select_related('user').get(user=user_object)

    username_profile_list = []
    username = ""

    if request.method == 'GET':
        username = request.GET.get('username')
        
        if username:
            # OPTIMIZED: Batch fetch profiles using select_related in one query
            username_profile_list = list(
                Profile.objects.select_related('user').filter(
                    user__username__icontains=username
                )
            )

    return render(request, 'search.html', {
        'user_profile': user_profile,
        'username_profile_list': username_profile_list,
        'username': username
    })

@login_required(login_url="signin")
def like_post(request):

    username = request.user.username
    post_id = request.GET.get('post_id')

    post = Post.objects.get(id=post_id)

    like = LikePost.objects.filter(post_id=post_id, username=username).first()

    if like is None:
        LikePost.objects.create(post_id=post_id, username=username)
        post.no_of_likes += 1
        post.save()
    else:
        like.delete()
        post.no_of_likes -= 1
        post.save()

    return redirect('/')

@login_required(login_url="signin")
def profile(request, pk):
    user_object = User.objects.get(username=pk)
    # OPTIMIZED: select_related avoids N+1
    user_profile = Profile.objects.select_related('user').get(user=user_object)
    user_posts = Post.objects.filter(user=pk)
    user_post_length = len(user_posts)

    follower = request.user.username
    user = pk

    if FollowersCount.objects.filter(follower=follower, user=user).exists():
        button_text = 'Unfollow'
    else:
        button_text = 'Follow'

    # OPTIMIZED: Use count() instead of len() for database counting
    user_followers = FollowersCount.objects.filter(user=pk).count()
    user_following = FollowersCount.objects.filter(follower=pk).count()



    context = {
        'user_object' : user_object,
        'user_profile' : user_profile,
        'user_posts' : user_posts,
        'user_post_length' : user_post_length,
        'button_text' : button_text,
        'user_followers' : user_followers,
        'user_following' : user_following,

    }

    return render(request, 'profile.html', context)

@login_required(login_url="signin")
def follow(request):
    if request.method == 'POST':
        follower = request.POST['follower']
        user = request.POST['user']

        if FollowersCount.objects.filter(follower=follower, user=user).first():
            delete_follower = FollowersCount.objects.get(follower=follower, user=user)
            delete_follower.delete()
            return redirect('/profile/'+user)
        else:
            new_follower = FollowersCount.objects.create(follower=follower, user=user)
            new_follower.save()
            return redirect('/profile/'+user)

    else:
        return(redirect('/'))

@login_required(login_url="signin")
def settings(request):
    # OPTIMIZED: select_related avoids N+1
    user_profile = Profile.objects.select_related('user').get(user=request.user)

    if request.method == 'POST':
        if request.FILES.get('image') == None:
            image = user_profile.profileimg
            bio = request.POST['bio']
            location = request.POST['location']

            user_profile.profileimg = image
            user_profile.bio = bio
            user_profile.location = location
            user_profile.save()
        if request.FILES.get('image') != None:
            image = request.FILES.get('image')
            bio = request.POST['bio']
            location = request.POST['location']

            user_profile.profileimg = image
            user_profile.bio = bio
            user_profile.location = location
            user_profile.save()
        
        return redirect('settings')
    return render(request, 'settings.html', {'user_profile': user_profile})


def signup(request):

    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 == password2:
            if User.objects.filter(email=email).exists():
                messages.info(request, 'Email already exists!')
                return redirect('signup')
            elif User.objects.filter(username=username).exists():
                messages.info(request, 'Username already exists!')
                return redirect('signup')
            else:
                user = User.objects.create_user(username=username, email=email, password=password1)
                user.save()

            ### log user settings
                user_login = auth.authenticate(username=username, password=password1)
                auth.login(request, user_login)


            ###profile section

                user_model = User.objects.get(username=username)
                new_profile = Profile.objects.create(user=user_model, id_user=user_model.id)
                new_profile.save()
                return redirect('settings')

        else:
            messages.info(request, 'Password Not Matching!!!')
            return redirect('signup')

    else:
        return render(request, 'signup.html')
    

def signin(request):

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('/')
        else:
            messages.info(request, 'Credentials Invalid')
            return redirect('signin')

    else:
        return render(request,'signin.html')


@login_required(login_url="signin")
def logout(request):
    auth.logout(request)
    return redirect('signin')