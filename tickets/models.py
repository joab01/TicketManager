from django.db import models
from django.contrib.auth.models import User
from uuid import uuid4
from django.core.exceptions import ValidationError
from django.utils import timezone
# Create your models here.

def event_date_validator(value):
    """
    This function validates the event date to be in the future.
    An event can't be in the past.
    """
    if value <= timezone.now():
        raise ValidationError("Event date is in the past.")
    
class Event(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )
    
    admin = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='events'
    )
    
    name = models.CharField(
        max_length=50
    )
    
    date = models.DateTimeField(
        auto_now_add=False,
        validators=[event_date_validator]
    )
    
    location = models.CharField(
        max_length=50
    )
    
    def __str__(self):
        return self.name
    
    
class Ticket(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )
    
    event = models.ForeignKey(
        Event, 
        on_delete=models.CASCADE, 
        related_name='tickets'
    )

    # Type of ticket
    TICKET_TYPES = [
        ('REG', 'Regular'),
        ('VIP', 'VIP'),
        ('VVIP', 'VVIP'),
    ]
    ticket_type = models.CharField(
        max_length=4, 
        choices=TICKET_TYPES
    )

    # Price of the ticket
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    
    max_quantity = models.PositiveIntegerField(
        null=True, 
        blank=True, 
        help_text="Leave blank for unlimited tickets"
    )

    def __str__(self):
        return f"{self.ticket_type} - {self.event.name}"
    
class BoughtTicket(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )
    
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name='purchases'
    )
    
    first_name = models.CharField(
        max_length=50
    )
    
    last_name = models.CharField(
        max_length=50
    )
    
    quantity = models.PositiveIntegerField(
        null=False,
        blank=False,
        default=1
    )
    
    bought_at = models.DateTimeField(
        auto_now_add=True
    )
    
    def clean(self):
        # Checks the maximum quantity of tickets is not exceeded
        if self.ticket.max_quantity is not None:
            total_sold = sum(p.quantity for p in self.ticket.purchases.all())
            if total_sold + self.quantity > self.ticket.max_quantity:
                raise ValidationError(
                    f"Cannot buy {self.quantity} tickets. Only {self.ticket.max_quantity - total_sold} left."
                )
                
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} - {self.ticket.ticket_type} - {self.ticket.event.name}"


