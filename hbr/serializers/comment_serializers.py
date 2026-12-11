
from rest_framework import serializers
from hbr.models import Comment


class CommentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Comment
        fields = [
            'id',
            'post',
            'parent_comment',
            'user',
            'text'
        ]

        read_only_fields = [
            'id',
            'user'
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

        if parent_comment and post:
            if parent_comment.post_id != post.pk:
                raise serializers.ValidationError({
                    'parent_comment': (
                        'O comentário pai pertence a outra publicação.'
                    )
                })

        return attrs
