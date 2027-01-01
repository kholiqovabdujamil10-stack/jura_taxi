from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Ride
from .serializers import RideSerializer
from taxi.models import Driver, Car

# Create your views here.


class RideListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        rides = Ride.objects.filter(passenger=request.user) | Ride.objects.filter(driver__user=request.user)
        serializer = RideSerializer(rides, many=True)
        return Response(serializer.data)


    def post(self, request):
        serializer = RideSerializer(data=request.data)
        if serializer.is_valid():
            tariff = serializer.validated_data['tariff']
            distance = serializer.validated_data['distance']

            if not tariff.is_active:
                return Response({'error': 'Tariff is not active'}, status=400)
            if distance <= 0:
                return Response({'error': 'Distance must be greater than 0'}, status=400)

            total_price = tariff.base_price + distance * tariff.price_per_km
            serializer.save(passenger=request.user, total_price=total_price)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)