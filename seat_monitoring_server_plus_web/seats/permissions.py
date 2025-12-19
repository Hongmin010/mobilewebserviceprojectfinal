from django.conf import settings
from rest_framework.permissions import BasePermission

class HasSecurityKey(BasePermission):
    def has_permission(self, request, view):
        key = request.headers.get("X-SECURITY-KEY", "")
        return bool(key) and key == getattr(settings, "SECURITY_KEY", "")
