from rest_framework import generics, status
from rest_framework.response import Response
from .models import CustomUser
from .serializers import SignUpSerializers
from rest_framework import permissions



class SignUpView(generics.CreateAPIView):
    permission_classes=[permissions.AllowAny,]
    queryset=CustomUser
    serializer_class=SignUpSerializers




