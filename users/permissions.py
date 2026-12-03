from rest_framework import permissions
from rest_framework.permissions import BasePermission


class IsModerator(permissions.BasePermission):
    """
    Права доступа модераторов
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        is_moderator = request.user.groups.filter(name='Модераторы').exists()
        return is_moderator

class IsOwner(BasePermission):
    """
    Права доступа владельца
    """
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user