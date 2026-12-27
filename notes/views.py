from django.shortcuts import render
from django.contrib.auth import get_user_model
from rest_framework import viewsets

from .models import Note
from .serializers import NoteSerializer


class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer

    def perform_create(self, serializer):
        owner = get_user_model().objects.first()  # Get the first user in the database
        serializer.save(owner=owner)
        