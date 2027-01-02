from django.urls import path
from .views import *
urlpatterns = [
    path('rides/', RideListCreateAPIView.as_view()),
    path('rides/available/', AvailableRidesAPIView.as_view()),
    path('rides/<int:pk>/accept/', AcceptRideAPIView.as_view())
]
