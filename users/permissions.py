from rest_framework import permissions


class IsModerator(permissions.BasePermission):
    """ Дает доступ только пользователям из группы 'Модераторы'. """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.groups.filter(name='Модераторы').exists()
