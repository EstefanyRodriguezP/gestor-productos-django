from django.contrib import admin
from django.contrib.admin import AdminSite
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin
from .models import Producto

# Register your models here.

# AdminSite personalizado
class MiAdminSite(AdminSite):
    site_header = 'Administración de Tienda'
    site_title = 'Panel de Gestión'
    index_title = 'Bienvenido al panel de administración'

    # Permite acceder a cualquier usuario activo y staff
    def has_permission(self, request):
        return request.user.is_active and request.user.is_staff

# Instancia del admin personalizado
mi_admin = MiAdminSite(name='mi_admin')


# Admin de Producto
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'creado_en')
    search_fields = ('nombre', 'descripcion')
    list_filter = ('creado_en',)
    readonly_fields = ('creado_en',)

    # Permisos para agregar, cambiar y eliminar
    def has_add_permission(self, request):
        return request.user.has_perm('productos.add_producto') or request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.has_perm('productos.change_producto') or request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.has_perm('productos.delete_producto') or request.user.is_superuser

    # Quitar acción delete_selected si el usuario no tiene permiso
    def get_actions(self, request):
        actions = super().get_actions(request)
        if not request.user.has_perm('productos.delete_producto'):
            if 'delete_selected' in actions:
                del actions['delete_selected']
        return actions


# Registro de modelos en el admin personalizado
mi_admin.register(Producto, ProductoAdmin)
mi_admin.register(User, UserAdmin)
mi_admin.register(Group, GroupAdmin)