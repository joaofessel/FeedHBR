from rest_framework import mixins, viewsets, status
from rest_framework.response import Response

from django.contrib.admin import action
from django.shortcuts import redirect, render,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse

from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework.authentication import (BasicAuthentication, SessionAuthentication,)
from rest_framework.permissions import (IsAuthenticated, IsAuthenticatedOrReadOnly,)


from hbr.serializers import CommunitySerializer
from .models import Community
from .permissions import IsOwnerOrReadOnly


# funçoes de comunidade

class CommunityViewSet(viewsets.ModelViewSet):
    queryset = Community.objects.all()
    serializer_class = CommunitySerializer
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly,IsOwnerOrReadOnly]


    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class CommunityDeleteViewSet(mixins.ListModelMixin,mixins.DestroyModelMixin,viewsets.GenericViewSet):
    queryset = Community.objects.all()
    serializer_class = CommunitySerializer
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]

    def _excluir(self, request, community_id):
        comunidade = get_object_or_404(Community, pk=community_id)

        if comunidade.owner_id != request.user.id:
            return Response(
                {"erro": "Apenas o dono da comunidade pode excluí-la."},
                status=status.HTTP_403_FORBIDDEN,
            )

        comunidade.delete()
        return Response(
            {"mensagem": f"Comunidade {community_id} excluída com sucesso."},
            status=status.HTTP_200_OK,
        )

    # POST /api/communities/delete/   body: {"id": 3}
    def create(self, request, *args, **kwargs):
        community_id = request.data.get("id")
        if community_id is None:
            return Response({"erro": "Informe o campo 'id' da comunidade."},
                            status=status.HTTP_400_BAD_REQUEST)
        try:
            community_id = int(community_id)
        except (TypeError, ValueError):
            return Response({"erro": "O 'id' deve ser um número inteiro."},
                            status=status.HTTP_400_BAD_REQUEST)
        return self._excluir(request, community_id)

    # DELETE /api/communities/delete/3/
    def destroy(self, request, *args, **kwargs):
        return self._excluir(request, kwargs["pk"])


def saudacao(request):
    return JsonResponse({"mensagem": "Olá, cliente!","servico": "catalogo"})


class CommunityJoinViewSet(CommunityViewSet):
    # GET api/communities/join/<id>/  -> usuário logado entra na comunidade
    def retrieve(self, request, *args, **kwargs):
        comunidade = get_object_or_404(Community, pk=kwargs.get("pk"))

        if not comunidade.active:
            return Response({"erro": "Esta comunidade está inativa."},
                            status=status.HTTP_400_BAD_REQUEST)

        if comunidade.members.filter(pk=request.user.pk).exists():
            return Response({"erro": "Você já participa desta comunidade."},
                            status=status.HTTP_409_CONFLICT)

        comunidade.members.add(request.user)
        return Response({"mensagem": f"Você entrou na comunidade '{comunidade.name}'.",
                         **self.get_serializer(comunidade).data},
                        status=status.HTTP_200_OK)

class CommunityLeaveViewSet(CommunityViewSet, mixins.DestroyModelMixin):

    def retrieve(self, request, *args, **kwargs):
        comunidade = get_object_or_404(Community, pk=kwargs.get("pk"))

        if not comunidade.members.filter(pk=request.user.pk).exists():
            return Response({"erro": "Você não participa desta comunidade."},
                            status=status.HTTP_400_BAD_REQUEST)

        comunidade.members.remove(request.user)
        return Response({"mensagem": f"Você saiu da comunidade '{comunidade.name}'.",
                         **self.get_serializer(comunidade).data},
                        status=status.HTTP_200_OK)