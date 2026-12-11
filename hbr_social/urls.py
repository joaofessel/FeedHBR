"""
URL configuration for hbr_social project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from hbr.views import CommunityDeleteViewSet, CommunityViewSet,saudacao,UserViewSet,CommunityJoinViewSet, CommunityLeaveViewSet
from hbr.views import CommentViewSet, CriarComentarioViewSet, CriarRespostaComentarioViewSet, ExcluirComentarioViewSet


router = DefaultRouter()

# Community
router.register("communities", CommunityViewSet, basename='community')
router.register("communities/delete", CommunityDeleteViewSet, basename='community-delete')
router.register("communities/join", CommunityJoinViewSet, basename='community-join')
router.register("communities/leave", CommunityLeaveViewSet, basename="community-leave")

#Comments
router.register("comentarios/post", CommentViewSet, basename="comentarios-post")
router.register("comentarios", CriarComentarioViewSet, basename="comentarios-criar")
router.register("comentarios/resposta", CriarRespostaComentarioViewSet, basename="comentarios-resposta")
router.register("comentarios/excluir", ExcluirComentarioViewSet, basename="comentarios-excluir")

# User
router.register("users", UserViewSet, basename='user')

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/ola/", saudacao),
    path("api/", include(router.urls)),
    path("api/auth/", include('rest_framework.urls', namespace='rest_framework')),

]
