from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from main.views import NotificationViewSet

router = DefaultRouter()
router.register(r'notifications', NotificationViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]


