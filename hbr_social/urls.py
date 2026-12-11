from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from hbr.views import CommunityViewSet,UserViewSet, CommentViewSet

from hbr.views import(
    CommunityViewSet,
    UserViewSet,
    csrf_token,
    login_view,
    me_view,
    logout_view,
)


router = DefaultRouter()

# Community
router.register(
    "communities",
    CommunityViewSet,
    basename='community'
)

#Comments
router.register(
    "comments",
    CommentViewSet,
    basename="comment"
)

# User
router.register(
    "users",
    UserViewSet,
    basename='user'
)

urlpatterns = [
    path("admin/", admin.site.urls),
    
    path("api/", include(router.urls)),
    
    path("api/auth/csrf/", csrf_token),
    path("api/auth/login/", login_view),
    path("api/auth/logout/", logout_view),
    path("api/auth/me/", me_view),
    
    path(
        "api/auth/",
        include('rest_framework.urls', namespace='rest_framework')
    ),
]
