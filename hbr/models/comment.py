from django.db import models
from . import Post, User


class Comment(models.Model):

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
    )

    user = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='comments'
    )

    text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f'Comentário(usuario: {self.user.name}, '
            f'post: {self.post.title})'
        )