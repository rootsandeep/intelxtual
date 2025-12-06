from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SocialMediaPostViewSet, trigger_collection

router = DefaultRouter()
router.register(r'posts', SocialMediaPostViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('collect/', trigger_collection, name='trigger-collection'),
]
