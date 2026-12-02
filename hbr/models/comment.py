from django.db import models
from . import Post, User

class Comment(models.Model):
    id = models.BigAutoField(primary_key=True) # pk
    
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    parent_comment = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies',
        db_column='parent_comment_id'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    text = models.TextField()

    class Meta:
        indexes = [
            models.Index(fields=['post']),
        ]

    
    def __str__(self):
        return f'Comentário(usuario: {self.user.name}, post: {self.post.title})'
