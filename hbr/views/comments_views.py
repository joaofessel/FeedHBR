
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
        'parent_comment'
    ).order_by('id')

    serializer_class = CommentSerializer

    authentication_classes = [SessionAuthentication]

    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsCommentAuthorOrReadOnly
    ]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
