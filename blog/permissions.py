from rest_framework import permissions

class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow authors of an object to edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        # safe methods are GET, HEAD, OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return True
        # Otherwise only author can write
        return obj.author == request.user
