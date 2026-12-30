from django.shortcuts import render
from django.contrib.auth import get_user_model
from rest_framework import viewsets, generics, permissions

from .models import Note
from .serializers import NoteSerializer, RegisterSerializer


class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer

    def get_queryset(self):
       return Note.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
       serializer.save(owner=self.request.user)

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]