from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from .models import Profile, Post, Comment, Like, Follow, Group
from .forms import PostForm, ProfileForm, GroupForm

# Create your views here.

def feed_view(request):
    if not request.user.is_authenticated:
        return redirect('welcome')
    
    following_ids = Follow.objects.filter(follower=request.user).values_list('following_id', flat=True)
    following_ids = list(following_ids) + [request.user.id] 

    posts = Post.objects.filter(
        author__id__in=following_ids,
        group__isnull=True
    ).order_by('-created_at')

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

def welcome_view(request):
    if request.user.is_authenticated:
        return redirect('feed')
    return render(request, 'social/welcome.html')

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
            return redirect('profile', username=user.username)
    else:
        form = UserCreationForm()
    return render(request, 'social/register.html', {'form': form})

def logout_confirmation_view(request):
    if not request.user.is_authenticated:
        return redirect('welcome')
    return render(request, 'social/logout.html')

@login_required(login_url='login')
def profile_view(request, username):
    target_user = get_object_or_404(User, username=username)
    profile, created = Profile.objects.get_or_create(user=target_user)

    following_relations=Follow.objects.filter(follower=target_user)

    user_groups = request.user.joined_groups.all()

    form = None

    if request.user == target_user:
        if request.method == 'POST':
                form = ProfileForm(request.POST, request.FILES, instance=profile)
                if form.is_valid():
                    form.save()
                    return redirect('profile', username=request.user.username)
        else:
            form = ProfileForm(instance=profile)

    context = {
        'profile': profile,
        'form': form,
        'following_relations': following_relations,
        'user_groups': user_groups,
    }
    return render(request, 'social/profile.html', context)

@login_required(login_url='login')
def explore_view(request):
    following_ids = list(Follow.objects.filter(follower=request.user).values_list('following_id', flat=True)) + [request.user.id]
    users_to_explore = User.objects.exclude(id__in=following_ids).exclude(id=request.user.id).order_by('?')[:4]

    groups = Group.objects.exclude(members=request.user).order_by('?')[:4]

    context = {
        'users': users_to_explore,
        'groups': groups,
    }

    return render(request, 'social/explore.html', context)

@login_required(login_url='welcome')
def settings_view(request):
    return render(request, 'social/settings.html')

@login_required(login_url='login')
def delete_account_view(request):
    if request.method == 'POST':
        user_to_delete = request.user
        logout(request)
        user_to_delete.delete()
        return redirect('welcome')
    return render(request, 'social/delete.html')

@login_required(login_url='welcome')
def groups_list_view(request):
    groups = Group.objects.all()
    user_groups = request.user.joined_groups.all()

    if request.method == 'POST':
        form = GroupForm(request.POST)
        if form.is_valid():
            new_group = form.save(commit=False)
            new_group.admin = request.user
            new_group.save()
            new_group.members.add(request.user)
            return redirect('groups_list')
    else:
        form = GroupForm()

    context = {
        'groups': groups,
        'user_groups': user_groups,
        'form': form,
    }
    return render(request, 'social/groups_list.html', context)

@login_required(login_url='login')
def join_group_view(request, group_id):
    if request.method == 'POST':
        group = get_object_or_404(Group, id=group_id)
        group.members.add(request.user)
    return redirect('groups_list')

@login_required(login_url='login')
def group_detail_view(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    is_member = request.user in group.members.all()

    posts = group.posts.all()

    if request.method == 'POST':
        if 'leave' in request.POST:
            group.members.remove(request.user)
            return redirect('explore')
        elif 'post_submit' in request.POST and is_member:
            form = PostForm(request.POST, request.FILES)
            if form.is_valid():
                new_post = form.save(commit=False)
                new_post.author = request.user
                new_post.group = group
                new_post.save()
                return redirect('group_detail', group_id=group.id)

    form = PostForm() if is_member else None

    context = {
        'group': group,
        'is_member': is_member,
        'posts': posts,
        'form': form,
    }
    return render(request, 'social/group_detail.html', context)

@login_required(login_url='login')
def toggle_like_view(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)
        like, created = Like.objects.get_or_create(user=request.user, post=post)

        if not created:
            like.delete()

        return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))
    return redirect('explore')

@login_required(login_url='login')
def comment_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Comment.objects.create(author=request.user, post=post, content=content)
            return redirect('feed')

    return render(request, 'social/comment.html', {'post': post})