from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import NoteViewSet, RegisterView

router = DefaultRouter()
router.register('notes', NoteViewSet, basename='note')

urlpatterns = [path('auth/register/', RegisterView.as_view(), name='register')] + router.urls