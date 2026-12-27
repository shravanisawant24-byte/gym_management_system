from rest_framework import viewsets
from .models import GymMembership
from .serializers import GymMembershipSerializer

class GymMembershipViewSet(viewsets.ModelViewSet):
    queryset = GymMembership.objects.all()
    serializer_class = GymMembershipSerializer