from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PhoneViewSet

router = DefaultRouter()
router.register(r'phones', PhoneViewSet)  # register the CRUD endpoints

urlpatterns = [
    path('', include(router.urls)),
]
