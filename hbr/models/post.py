from django.db import models
from . import User, Community


class Post(models.Model):
    id = models.BigAutoField(primary_key=True)
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts'
    )

    community = models.ForeignKey(
        Community,
        on_delete=models.CASCADE,
        related_name='posts',
        null=True,
        blank=True  
    )

    # image futuramente criar uma tabela imagem e relacionar

    title = models.CharField(max_length=120)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    liked_by = models.ManyToManyField(
        User,
        related_name='liked_posts',
        blank=True
    )


    def __str__(self):
        comunidade = (
            self.community.name
            if self.community
            else "Sem comunidade"
        )

        return (
            f'Postagem: {self.title}, '
            f'comunidade: {comunidade}'
        )