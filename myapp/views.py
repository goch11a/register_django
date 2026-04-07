from rest_framework import generics
from .models import ModelRegister
from .serializers import RegisterSerializer

class RegisterView(generics.CreateAPIView):
    queryset = ModelRegister.objects.all()
    serializer_class = RegisterSerializer
    