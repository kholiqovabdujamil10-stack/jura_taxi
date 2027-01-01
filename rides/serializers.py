from rest_framework import serializers
from .models import Ride


class RideSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ride
        fields = '__all__'
        read_only_fields = ['passenger', 'driver', 'total_price', 'status', 'is_paid', 'created_at']