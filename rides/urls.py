from django.urls import path
from .views import *
urlpatterns = [
    path('rides/', RideListCreateAPIView.as_view()),
    path('rides/available/', AvailableRidesAPIView.as_view()),
    path('rides/<int:pk>/accept/', AcceptRideAPIView.as_view()),
    path('rides/<int:pk>/start/', StartRideAPIView.as_view()),
    path('rides/<int:pk>/complete/', CompleteRideAPIView.as_view()),
    path('rides/<int:pk>/cancel/', CancelRideAPIView.as_view()),
    path('rides/<int:pk>/pay/', PayRideAPIView.as_view())
    
]
