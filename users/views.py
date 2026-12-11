from rest_framework import viewsets
from django.contrib.auth import get_user_model
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny

from users.models import Payment
from users.serializers import UserSerializer, PaymentSerializer
from users.permissions import IsOwnerOrSuperuser, IsPaymentOwnerOrSuperuser

User = get_user_model()

class UsersViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    permission_classes = [IsOwnerOrSuperuser]

    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            return User.objects.none()
        if user.is_superuser:
            return User.objects.all()
        return User.objects.filter(pk=user.pk)

class UserCreateAPIView(CreateAPIView):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = (AllowAny,)


class PaymentsViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentSerializer
    permission_classes = [IsPaymentOwnerOrSuperuser]

    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            return Payment.objects.none()
        if user.is_superuser:
            return Payment.objects.all()
        return Payment.objects.filter(user=user)
