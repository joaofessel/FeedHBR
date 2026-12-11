from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import (
    ensure_csrf_cookie,
    csrf_protect
)
from django.http import JsonResponse
from django.views.decorators.http import (
    require_GET,
    require_POST
)

from rest_framework.decorators import (
    api_view,
    permission_classes
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


@require_GET
@ensure_csrf_cookie
def csrf_token(request):
    return JsonResponse({"mensagem": "Token CSRF disponibilizado."})


@require_POST
@csrf_protect
def login_view(request):
    import json

    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"erro": "Dados JSON inválidos."},
            status=400
        )

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return JsonResponse(
            {"erro": "Informe username e password."},
            status=400
        )

    user = authenticate(
        request,
        username=username,
        password=password
    )

    if user is None:
        return JsonResponse(
            {"erro": "Usuário ou senha inválidos."},
            status=401
        )

    login(request, user)

    return JsonResponse({
        "mensagem": "Login realizado com sucesso.",
        "user": {
            "id": user.pk,
            "username": user.username,
            "name": user.name
        }
    })


@require_POST
@csrf_protect
def logout_view(request):
    logout(request)
    
    return JsonResponse({
        "mensagem": "Logout realizado com sucesso."
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me_view(request):
    user = request.user

    return Response({
        'id': user.pk,
        'username': user.username,
        'name': user.name,
        'email': user.email
    })
    
