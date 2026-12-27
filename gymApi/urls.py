from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import GymMembershipViewSet
from . import views

router = DefaultRouter()
router.register(r'memberships', GymMembershipViewSet)

urlpatterns = [
    # REST API URLs
    path('api/', include(router.urls)),

    # HTML Template URLs
    path('', views.gym_list, name='gym_list'),
    path('create/', views.gym_create, name='gym_create'),
    path('update/<int:pk>/', views.gym_update, name='gym_update'),
    path('delete/<int:pk>/', views.gym_delete, name='gym_delete'),
]