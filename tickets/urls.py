from rest_framework import routers
from .views import *

router = routers.DefaultRouter()
router.register(r'events', EventViewSet)

urlpatterns = [
    path('', index),
    path('api/', include(router.urls))
]