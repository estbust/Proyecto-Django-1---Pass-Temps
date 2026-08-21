from django.contrib import admin
from .models import Profile, Post, Comment, Like, Follow

admin.site.register(Profile)
admin.site.register(Like)
admin.site.register(Follow)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('author', 'created_at')
    search_fields = ('content', 'author__username')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'created_at')