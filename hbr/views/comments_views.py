from rest_framework import viewsets
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from hbr.models import Comment
from hbr.serializers import CommentSerializer
from hbr.permissions import IsCommentAuthorOrReadOnly


class CommentViewSet(viewsets.ModelViewSet):

    queryset = Comment.objects.select_related(
        'user',
        'post',
        'post__community',
        'parent_comment'
    ).order_by('id')

    serializer_class = CommentSerializer

    authentication_classes = [
        SessionAuthentication
    ]

    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsCommentAuthorOrReadOnly
    ]

    def get_queryset(self):

        queryset = super().get_queryset()

        # GET /api/comments/?post=3
        # Retorna somente comentários da publicação selecionada

        post_id = self.request.query_params.get('post')

        if post_id and post_id.isdigit():
            queryset = queryset.filter(post_id=post_id)

        return queryset

    def perform_create(self, serializer):

        serializer.save(
            user=self.request.user
        )