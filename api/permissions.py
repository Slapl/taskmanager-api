from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        #for everyone to read
        if request.method in permissions.SAFE_METHODS:
            return True
        #user is owner
        return obj.owner == request.user

class IsProjectMember(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            #checks if user even exist and id check with request
            return obj.project.members.filter(id=request.user.id).exists() or obj.project.owner == request.user
        return obj.project.owner == request.user