from django.urls import path
from rest_framework.permissions import AllowAny
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users.apps import UsersConfig
from users.views import (UserCreateAPIView, UserUpdateAPIView, UserDestroyAPIView, UsersViewSet, PaymentsViewSet,
                         PaymentCreateAPIView, PaymentUpdateAPIView, PaymentDestroyAPIView)

app_name = UsersConfig.name

router = DefaultRouter()
router.register('users', UsersViewSet, basename='users')
router.register('payments', PaymentsViewSet, basename='payments')

urlpatterns = [
        path("token/", TokenObtainPairView.as_view(permission_classes=(AllowAny,)), name="token_obtain_pair"),
        path("token/refresh/", TokenRefreshView.as_view(permission_classes=(AllowAny,)),
           name="token_refresh"),

        path("users/register/", UserCreateAPIView.as_view(), name="user-register"),
        path("users/<int:pk>/update/", UserUpdateAPIView.as_view(), name="user-update"),
        path("users/<int:pk>/delete/", UserDestroyAPIView.as_view(), name="user-delete"),

        path("payments/create/", PaymentCreateAPIView.as_view(), name="payments-create"),
        path("payments/<int:pk>/update/", PaymentUpdateAPIView.as_view(), name="payments-update"),
        path("payments/<int:pk>/delete/", PaymentDestroyAPIView.as_view(), name="payments-delete"),

] + router.urls
