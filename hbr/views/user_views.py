from django.shortcuts import render
from django.http import JsonResponse
from rest_framework import viewsets
from rest_framework.authentication import (
    BasicAuthentication, SessionAuthentication
)
from rest_framework.permissions import (
    IsAuthenticatedOrReadOnly
)
from hbr.models import User
from hbr.serializers import UserSerializer


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.order_by('id')
    serializer_class = UserSerializer
    authentication_classes = [
        BasicAuthentication, SessionAuthentication
    ]
    permission_classes = [IsAuthenticatedOrReadOnly]


    def get_queryset(self):
        qs = User.objects.all()

        name = self.request.query_params.get('name')
        email = self.request.query_params.get('email')
        
        if name and email:
            qs = qs.filter(
                name__icontains=name,
                email__icontains=email
            )

        elif name:
            qs = qs.filter(name__icontains=name)

        elif email:
            qs = qs.filter(email__icontains=email)

        return qs