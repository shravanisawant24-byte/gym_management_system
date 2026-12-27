from rest_framework import serializers
from .models import GymMembership

class GymMembershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = GymMembership
        fields = '__all__'