from django.contrib import admin
from .models import GymMembership

@admin.register(GymMembership)
class GymMembershipAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'city', 'membership_type')
    list_filter = ('membership_type', 'city')
    search_fields = ('name', 'city')