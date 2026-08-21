from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Profile, Post, Comment, Like, Follow
from .forms import PostForm

# Create your views here.

def feed_view(request):
    following_ids = Follow.objects.filter(follower=request.user).values_list('following_id', flat=True)
    following_ids = list(following_ids) + [request.user.id] 
    posts = Post.objects.filter(author__id__in=following_ids)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('feed')
    else:
        form = PostForm()

    context = {
        'posts': posts,
        'form': form,
        'following_ids': following_ids,
    }
    return render(request, 'social/feed.html', context)

def toggle_follow(request, user_id):
    target_user = get_object_or_404(User, id=user_id)

    if request.user != target_user:
        follow_relation, created = Follow.objects.get_or_create(follower=request.user, following=target_user)

        if not created:
            follow_relation.delete()

    return redirect('feed')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('feed')
    else:
        form = UserCreationForm()
    return render(request, 'social/register.html', {'form': form})