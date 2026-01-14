from django.shortcuts import render, HttpResponse
from rest_framework import viewsets
from .models import Event, Ticket
from .serializers import EventSerializer, TicketSerializer

# REST API Views
class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer