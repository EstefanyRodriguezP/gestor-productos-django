from django.test import TestCase, Client
from django.contrib.auth.models import User, Group, Permission
from django.urls import reverse
from .models import Producto

# Create your tests here.
class PermisosAdminTests(TestCase):
    def setUp(self):
        # crear producto
        self.producto = Producto.objects.create(
            nombre='Test', descripcion='Desc', precio=10.0, stock=5
        )

        # crear usuarios y grupos como en script
        self.admin = User.objects.create_user('admin_prueba', password='AdminPass123')
        self.admin.is_staff = True
        self.admin.is_superuser = True
        self.admin.save()

        self.gestor = User.objects.create_user('gestor_prueba', password='GestorPass123')
        self.gestor.is_staff = True
        self.gestor.save()

        ct = Producto._meta.app_label + '.' + Producto._meta.model_name
        # Asignar permisos: gestor: add & change, no delete
        add_perm = Permission.objects.get(codename='add_producto')
        change_perm = Permission.objects.get(codename='change_producto')
        view_perm = Permission.objects.get(codename='view_producto')
        self.gestor.user_permissions.add(add_perm, change_perm, view_perm)

        self.client = Client()

    def test_gestor_no_puede_borrar(self):
        self.client.login(username='gestor_prueba', password='GestorPass123')
        delete_url = reverse('admin:productos_producto_delete', args=[self.producto.id])
        response = self.client.post(delete_url, follow=True)
        # esperamos redirección a 'acceso denegado' o 403
        self.assertIn(response.status_code, (302, 403, 200))
        # comprobar que el objeto aún existe
        self.assertTrue(Producto.objects.filter(pk=self.producto.pk).exists())

    def test_superuser_puede_borrar(self):
        self.client.login(username='admin_prueba', password='AdminPass123')
        delete_url = reverse('admin:productos_producto_delete', args=[self.producto.id])
        response = self.client.post(delete_url, {'post': 'yes'}, follow=True)
        # ahora el objeto debe desaparecer
        self.assertFalse(Producto.objects.filter(pk=self.producto.pk).exists())