from django.urls import path
from .views import *
urlpatterns = [
    path('rides/', RideListCreateAPIView.as_view())
    
]
