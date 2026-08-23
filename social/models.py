from django.db import models
from django.contrib.auth.models import Group, User

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to='profile_images/', default='default-avatar.png', blank=True)
    hobbies = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f'Perfil de {self.user.username}'

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    image = models.ImageField(upload_to='posts/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    group = models.ForeignKey('Group', on_delete=models.CASCADE, related_name='posts', null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Post de {self.author.username} - {self.created_at.strftime("%Y-%m-%d %H:%M:%S")}'

class Comment(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'Comentario de {self.author.username} en {self.post.id} - {self.created_at.strftime("%Y-%m-%d %H:%M:%S")}'

class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'post')

    def __str__(self):
        return f'Like de {self.user.username} en {self.post.id}'

class Follow(models.Model):
    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    following = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('follower', 'following')

    def __str__(self):
        return f'{self.follower.username} sigue a {self.following.username}'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not Follow.objects.filter(follower=self.following, following=self.follower).exists():
            Follow.objects.create(follower=self.following, following=self.follower)

    def delete(self, *args, **kwargs):
        follower_user = self.follower
        following_user = self.following
        
        super().delete(*args, **kwargs)
        
        inverso = Follow.objects.filter(follower=following_user, following=follower_user).first()

        if inverso:
            inverso.delete()

class Group(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    admin = models.ForeignKey(User, on_delete=models.CASCADE, related_name='admin_groups')
    members = models.ManyToManyField(User, related_name='joined_groups', blank=True)

    def __str__(self):
        return self.name