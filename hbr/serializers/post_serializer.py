from rest_framework import serializers

from hbr.models import Post, Community


class MemberCommunityField(serializers.PrimaryKeyRelatedField):
    """Só aceita (e lista) comunidades das quais o usuário logado é membro."""

    def get_queryset(self):
        request = self.context.get("request")
        if request and request.user.is_authenticated:
            return Community.objects.filter(members=request.user)
        return Community.objects.none()


class PostSerializer(serializers.ModelSerializer):
    community = MemberCommunityField(required=False, allow_null=True)
    likes_count = serializers.IntegerField(source="liked_by.count", read_only=True)

    class Meta:
        model = Post
        fields = [
            "id",
            "user",
            "community",
            "title",
            "text",
            "created_at",
            "liked_by",
            "likes_count",
        ]
        read_only_fields = ["id", "user", "created_at", "liked_by"]

    def validate_community(self, community):
        # a comunidade só pode ser definida na criação
        if self.instance and community != self.instance.community:
            raise serializers.ValidationError(
                "Não é possível mudar a comunidade de uma postagem."
            )
        return community