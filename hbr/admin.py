from django.contrib import admin
from .models import User, Community, Post, Comment

admin.site.register(User)
admin.site.register(Community)
admin.site.register(Comment)
admin.site.register(Post)