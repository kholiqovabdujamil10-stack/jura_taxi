from django.shortcuts import render
from rest_framework.views import APIView
from django.db.models import Q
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
        tariff = request.query_params.get('tariff')
        search = request.query_params.get('search')
        min_price = request.query_params.get('min_price')
        max_price = request.query_params.get('max_price')
        if tariff:
            rides = rides.filter(tariff_id=tariff)

        if search:
            rides = rides.filter(Q(pickup_address__icontains=search) | Q(destination_address__icontains=search))

        if min_price:
            rides = rides.filter(total_price__gte=min_price)

        if max_price:
            rides = rides.filter(total_price__lte=max_price)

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





class AvailableRidesAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        driver = Driver.objects.filter(user=request.user, is_active=True).first()

        if not driver:
            return Response({'error': 'You are not an active driver'}, status=403)
        rides = Ride.objects.filter(status='pending', driver=None)
        serializer = RideSerializer(rides, many=True)
        return Response(serializer.data)





class AcceptRideAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, pk):
        driver = Driver.objects.filter(user=request.user, is_active=True).first()
        if not driver:
            return Response({'error': 'You are not an active driver'}, status=403)
        car = Car.objects.filter(driver=driver).first()
        
        if not car:
            return Response({'error': 'You do not have a car'}, status=400)
        active_ride = Ride.objects.filter(driver=driver, status__in=['accepted', 'in_progress']).first()

        if active_ride:
            return Response({'error': 'You already have an active ride'}, status=400)
        ride = Ride.objects.filter(id=pk, status='pending', driver=None).first()
        if not ride:
            return Response({'error': 'Ride not found'}, status=404)
        ride.driver = driver
        ride.status = 'accepted'
        ride.save()
        serializer = RideSerializer(ride)
        return Response(serializer.data, status=200)