from rest_framework.permissions import BasePermission


# class IsModerator(permissions.BasePermission):
#     """
#     Права доступа модераторов
#     """
#     def has_permission(self, request, view):
#         if not request.user or not request.user.is_authenticated:
#             return False
#         is_moderator = request.user.groups.filter(name='Модераторы').exists()
#         return is_moderator
#
# class IsOwner(BasePermission):
#     """
#     Права доступа владельца
#     """
#     def has_object_permission(self, request, view, obj):
#         return obj.owner == request.user




class IsModerator(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name='moderators').exists()
        )


class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user or request.user.is_superuser


class IsOwnerOrSuperuser(BasePermission):
    """Полный CRUD на пользователей — только супер или сам пользователь."""

    def has_permission(self, request, view):
        user = request.user
        # список закрыт для всех, кроме супера
        if getattr(view, 'action', None) == 'list':
            return bool(user and user.is_authenticated and user.is_superuser)
        return bool(user and user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        # чтение, изменение, удаление — супер или хозяин
        return obj == user or user.is_superuser
