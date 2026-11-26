from rest_framework.permissions import BasePermission
class EsPropietarioOAdmin(BasePermission):
    def has_object_permission(self,request,view,obj):
        return bool(request.user and request.user.is_staff) or getattr(obj,"usuario_id",None)==request.user.id
