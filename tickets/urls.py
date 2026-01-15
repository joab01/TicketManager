from django.urls import path, include
from rest_framework import routers
from .views import *

router = routers.DefaultRouter()
router.register(r'events', EventViewSet)
router.register(r'tickets', TicketViewSet)
router.register(r'bought_tickets', BoughtTicketViewSet)

urlpatterns = [
    path('api/', include(router.urls))
]