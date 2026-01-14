from django.shortcuts import render, HttpResponse
from rest_framework import viewsets
from .models import Event
from .serializers import EventSerializer

# REST API Views
class EventViewSet(viewsets.ModelViewSet):
    queryset = Prompt.objects.all()
    serializer_class = EventSerializer
