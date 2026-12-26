from rest_framework import permissions


class CheckOwnerProduct(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS: # get, option, head
            return True
        elif request.user == obj.owner:
            return True














