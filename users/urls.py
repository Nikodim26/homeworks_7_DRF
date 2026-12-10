from django.urls import path, include
from rest_framework.routers import DefaultRouter

from users.apps import UsersConfig
from users.views import UsersViewSet, PaymentsViewSet

app_name = UsersConfig.name

router = DefaultRouter()
router.register(r'users', UsersViewSet, basename='user')
router.register(r'payments', PaymentsViewSet, basename='payment')

urlpatterns = [
    path('', include(router.urls)),
]
