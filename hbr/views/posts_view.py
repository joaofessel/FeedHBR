from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated

from hbr.models import Post
from hbr.serializers import PostSerializer
from hbr.permissions import IsAuthorOrReadOnly


class PostViewSet(viewsets.ModelViewSet):
    queryset = (
        Post.objects
        .select_related("user", "community")
        .prefetch_related("liked_by")
        .order_by("-created_at")
    )
    serializer_class = PostSerializer

    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        # a comunidade é opcional (post público) e, quando enviada,
        # o PostSerializer já garante que o usuário é membro dela
        serializer.save(user=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def like(self, request, pk=None):
        post = self.get_object()

        if post.liked_by.filter(pk=request.user.pk).exists():
            return Response(
                {"erro": "Você já curtiu esta postagem."},
                status=status.HTTP_409_CONFLICT
            )

        post.liked_by.add(request.user)

        return Response(
            {
                "mensagem": f"Você curtiu '{post.title}'.",
                "post": self.get_serializer(post).data
            },
            status=status.HTTP_200_OK
        )

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def unlike(self, request, pk=None):
        post = self.get_object()

        if not post.liked_by.filter(pk=request.user.pk).exists():
            return Response(
                {"erro": "Você não curtiu esta postagem."},
                status=status.HTTP_400_BAD_REQUEST
            )

        post.liked_by.remove(request.user)

        return Response(
            {
                "mensagem": f"Você removeu a curtida de '{post.title}'.",
                "post": self.get_serializer(post).data
            },
            status=status.HTTP_200_OK
        )