from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Leitura liberada; alterar ou excluir só o dono."""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner == request.user


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Leitura liberada; alterar ou excluir só o autor (campo `user`)."""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user


# alias para não quebrar o que já importa o nome antigo
IsCommentAuthorOrReadOnly = IsAuthorOrReadOnly