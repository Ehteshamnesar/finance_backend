from rest_framework import permissions

class IsAdminUserRole(permissions.BasePermission):
    def has_permission(self, request, view):
        # Superuser ya Admin role wale ko allow karo
        return bool(request.user and request.user.is_authenticated and (request.user.role == 'ADMIN' or request.user.is_superuser))

class RecordAccessPolicy(permissions.BasePermission):
    def has_permission(self, request, view):
        if not bool(request.user and request.user.is_authenticated):
            return False
        # Agar admin/superuser hai toh full access (POST, PUT, DELETE)
        if request.user.role == 'ADMIN' or request.user.is_superuser:
            return True
        # Baaki sab ko sirf GET (Safe method) access
        if request.method in permissions.SAFE_METHODS:
            return True
        return False

class CanViewDashboard(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and (request.user.role in ['ADMIN', 'ANALYST'] or request.user.is_superuser))