from rest_framework import routers
from .views import ProductViewSet, OrderViewSet
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'orders', OrderViewSet)

urlpatterns = [
    path('', include(router.urls)),
]