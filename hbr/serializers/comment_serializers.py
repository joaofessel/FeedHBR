from rest_framework import serializers
from hbr.models import Comment


class CommentSerializer(serializers.ModelSerializer):

    user_name = serializers.CharField(
        source='user.name',
        read_only=True
    )

    username = serializers.CharField(
        source='user.username',
        read_only=True
    )

    class Meta:
        model = Comment

        fields = [
            'id',
            'post',
            'parent_comment',
            'user',
            'user_name',
            'username',
            'text',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'user',
            'created_at',
        ]

    def validate(self, attrs):

        post = attrs.get(
            'post',
            self.instance.post if self.instance else None
        )

        parent_comment = attrs.get(
            'parent_comment',
            self.instance.parent_comment if self.instance else None
        )

        # Post e comentário pai só podem ser definidos na criação
        if self.instance:

            if (
                'post' in attrs
                and attrs['post'] != self.instance.post
            ):
                raise serializers.ValidationError({
                    'post': (
                        'Não é possível mudar a publicação '
                        'de um comentário.'
                    )
                })

            if (
                'parent_comment' in attrs
                and attrs['parent_comment'] != self.instance.parent_comment
            ):
                raise serializers.ValidationError({
                    'parent_comment': (
                        'Não é possível mudar o comentário pai.'
                    )
                })

        # Verifica se o comentário pai pertence à mesma publicação
        if parent_comment and post:

            if parent_comment.post_id != post.pk:
                raise serializers.ValidationError({
                    'parent_comment': (
                        'O comentário pai pertence a outra publicação.'
                    )
                })

        # Em posts de comunidade, somente membros podem comentar
        request = self.context.get('request')

        if (
            not self.instance
            and post
            and post.community_id
            and request
            and request.user.is_authenticated
        ):

            if not post.community.members.filter(
                pk=request.user.pk
            ).exists():

                raise serializers.ValidationError({
                    'post': (
                        'Você precisa participar da comunidade '
                        'para comentar nesta publicação.'
                    )
                })

        return attrs