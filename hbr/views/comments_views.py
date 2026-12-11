from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated

from django.shortcuts import get_object_or_404

from hbr.models import Post, Comment


#Listar comentários
class CommentViewSet(viewsets.ViewSet):
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]

    def recuperar(self, request, pk=None):
        postagem = get_object_or_404(Post, pk=pk)

        comentarios_raiz = Comment.objects.filter(
            post=postagem,
            parent_comment__isnull=True
        ).order_by("-id")

        comentarios_formatados = [
            self._montar_arvore_comentarios(comentario)
            for comentario in comentarios_raiz
        ]

        return Response({
            "id_post": postagem.id,
            "titulo_post": postagem.title,
            "comentarios": comentarios_formatados
        })

    def montar_arvore_comentarios(self, comentario):
        return {
            "id": comentario.id,
            "texto": comentario.text,
            "nome_usuario": comentario.user.name,
            "respostas": [
                self.montar_arvore_comentarios(resposta)
                for resposta in comentario.replies.all().order_by("id")
            ]
        }

#Criar comentário

class CriarComentarioViewSet(viewsets.ViewSet):
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated]

    # POST /api/comentarios/
    def create(self, request):
        id_post = request.data.get("id_post")
        texto_comentario = request.data.get("texto")

        if not id_post or not texto_comentario:
            return Response(
                {"erro": "Os campos 'id_post' e 'texto' são obrigatórios."},
                status=status.HTTP_400_BAD_REQUEST
            )

        postagem = get_object_or_404(Post, pk=id_post)

        novo_comentario = Comment.objects.create(
            post=postagem,
            user=request.user,
            text=texto_comentario
        )

        return Response({
            "mensagem": "Comentário criado com sucesso.",
            "id_comentario": novo_comentario.id
        }, status=status.HTTP_201_CREATED)

#Comentar em um comentário

class CriarRespostaComentarioViewSet(viewsets.ViewSet):
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated]

    # POST /api/comentarios/resposta/
    def create(self, request):
        id_comentario_pai = request.data.get("id_comentario_pai")
        texto_resposta = request.data.get("texto")

        if not id_comentario_pai or not texto_resposta:
            return Response(
                {"erro": "Os campos 'id_comentario_pai' e 'texto' são obrigatórios."},
                status=status.HTTP_400_BAD_REQUEST
            )

        comentario_pai = get_object_or_404(Comment, pk=id_comentario_pai)

        nova_resposta = Comment.objects.create(
            post=comentario_pai.post,
            user=request.user,
            text=texto_resposta,
            parent_comment=comentario_pai
        )

        return Response({
            "mensagem": "Resposta criada com sucesso.",
            "id_resposta": nova_resposta.id
        }, status=status.HTTP_201_CREATED)

#Deletar comentários
class ExcluirComentarioViewSet(viewsets.ViewSet):
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated]

    def destroy(self, request, pk=None):
        comentario = get_object_or_404(Comment, pk=pk)

        # Apenas o dono pode excluir
        if comentario.user != request.user:
            return Response(
                {"erro": "Você não pode excluir um comentário que não é seu."},
                status=status.HTTP_403_FORBIDDEN
            )

        comentario.delete()

        return Response(
            {"mensagem": "Comentário excluído com sucesso."},
            status=status.HTTP_200_OK
        )