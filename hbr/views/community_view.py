from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated

from hbr.serializers import CommunitySerializer
from hbr.models import Community, User
from hbr.permissions import IsOwnerOrReadOnly

User = get_user_model()

class CommunityViewSet(viewsets.ModelViewSet):
    queryset = Community.objects.all()
    serializer_class = CommunitySerializer

    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticatedOrReadOnly])
    def join(self, request, pk=None):
        community = self.get_object()

        if not community.is_active:
            return Response(
                {"erro": "Esta comunidade está inativa."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if community.members.filter(pk=request.user.pk).exists():
            return Response(
                {"erro": "Você já participa desta comunidade."},
                status=status.HTTP_409_CONFLICT
            )

        community.members.add(request.user)

        return Response(
            {
                "mensagem": f"Você entrou na comunidade '{community.name}'.",
                "community": self.get_serializer(community).data
            },
            status=status.HTTP_200_OK
        )


    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticatedOrReadOnly])
    def leave(self, request, pk=None):
        community = self.get_object()

        if not community.members.filter(pk=request.user.pk).exists():
            return Response(
                {"erro": "Você não participa desta comunidade."},
                status=status.HTTP_400_BAD_REQUEST
            )

        community.members.remove(request.user)

        return Response(
            {
                "mensagem": f"Você saiu da comunidade '{community.name}'.",
                "community": self.get_serializer(community).data
            },
            status=status.HTTP_200_OK
        )

    
    @action(
        detail=True,
        methods=['post'],
        permission_classes=[IsAuthenticated]
    )
    def change_owner(self, request, pk=None):
        community = self.get_object()

        new_owner_id = request.data.get('new_owner_id')

        if not new_owner_id:
            return Response(
                {"erro": "Informe o ID do novo proprietário."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not community.members.filter(pk=request.user.pk).exists():
            return Response(
                {"erro": "Você não participa desta comunidade."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if community.owner_id != request.user.pk:
            return Response(
                {"erro": "Você não é o dono desta comunidade."},
                status=status.HTTP_403_FORBIDDEN
            )

        if community.owner_id == int(new_owner_id):
            return Response(
                {"erro": "Este usuário já é o proprietário."},
                status=status.HTTP_400_BAD_REQUEST
            )
            
        if not community.members.filter(pk=new_owner_id).exists():
            return Response(
                {"erro": "O novo proprietário não participa desta comunidade."},
                status=status.HTTP_400_BAD_REQUEST
            )

        new_owner = get_object_or_404(User, pk=new_owner_id)

        community.owner = new_owner
        community.save()

        return Response(
            {
                "mensagem": (
                    f"A propriedade da comunidade '{community.name}' "
                    f"foi transferida para '{new_owner.name}'."
                ),
                "community": self.get_serializer(community).data
            },
            status=status.HTTP_200_OK
        )