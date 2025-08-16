from rest_framework import permissions

class IsOwnerOrAdmin(permissions.BasePermission):

    def has_permission(self, request, view):
         user_id = view.kwargs.get('user_id')
         if not request.user or not request.user.is_authenticated:
            return False
         return request.user.id == user_id or request.user.is_staff
