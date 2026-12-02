from . import User
from django.db import models


class Community(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    active = models.BooleanField(default=True)
    
    # Relacionamento N:N com User usando a tabela intermediária explicitada no diagrama
    members = models.ManyToManyField(
        User,
        related_name='communities'
    )

    def __str__(self):
        return f'Comunidade(Nome: {self.name}, Id: {self.id}, Ativo: {self.active})' # futuramente adicionar um quantidade de membros