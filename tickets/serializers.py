from rest_framework import serializers
from .models import Event, Ticket

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = [
            "id",
            "admin",
            "name",
            "date",
            "location",
        ]
        

class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = [
            "event",
            "ticket_type",
            "price",
            "max_quantity",
        ]
