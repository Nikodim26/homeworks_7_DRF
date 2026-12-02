from rest_framework import permissions


class IsModerator(permissions.BasePermission):
    """
    Модератор может просматривать и редактировать любые уроки и курсы,
    но не может создавать и удалять их.
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        is_moderator = request.user.groups.filter(name='Модераторы').exists()

        if is_moderator:
            if request.method in ('GET', 'HEAD', 'OPTIONS', 'PUT', 'PATCH'):
                return True
            return False

        return False
