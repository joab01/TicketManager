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
    
