# Plataforma de Gestión de Productos - Django

Repositorio del proyecto desarrollado durante el Bootcamp Full Stack Python - Skillnest.

---

## Descripción del Proyecto

**Plataforma de gestión de productos** para una tienda en línea, desarrollada con Django.  
Incluye un **panel de administración personalizado** que permite gestionar productos, usuarios y permisos según roles.

**Tecnologías utilizadas:**
- Python 3.12
- Django 5.x
- SQLite (por defecto, se puede cambiar a MySQL/PostgreSQL)
- HTML/CSS para templates personalizados

---

## Funcionalidades

- Panel de administración personalizado (`MiAdminSite`)  
- Gestión de productos (crear, editar, eliminar)  
- Control de acceso basado en **roles y permisos**:  
  - Superusuario: acceso completo  
  - Gestores de productos: agregar y modificar productos  
  - Usuarios con permisos limitados: solo lectura  
- Plantillas personalizadas de login y lockout  
- Fixtures de ejemplo para productos, usuarios y grupos  
- Manejo de permisos y restricciones según rol  

---

## Instalación y Configuración

1. **Clonar el repositorio:**

```bash
git clone https://github.com/EstefanyRodriguezP/gestor-productos-django.git
cd gestor-productos-django
```
2. **Crear y activar el entorno virtual:**
```bash
python -m venv django_env
# Windows
django_env\Scripts\activate
# macOS/Linux
source django_env/bin/activate
```
3. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```
4. **Ejecutar migraciones:**
```bash
python manage.py migrate
```
5. **Crear superusuario (opcional):**
```bash
python manage.py createsuperuser
```
6. **Cargar fixtures de ejemplo (opcional):**
```bash
python manage.py loaddata productos/fixtures/initial_data.json
```
7. **Ejecutar el servidor de desarrollo:**
```bash
python manage.py runserver
```
8. **Acceder al panel administrativo:**
```bash
http://127.0.0.1:8000/admin/
```

---

## Estructura del proyecto
```bash
tienda/
│
├── productos/
│   ├── fixtures/          # Fixtures JSON de ejemplo
│   ├── migrations/
│   ├── admin.py           # Admin personalizado
│   ├── models.py
│   └── views.py
│
├── tienda/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
│   └── admin/             # Login y lockout personalizados
│
├── manage.py
└── requirements.txt
```

---

## Contribuciones

Este proyecto fue desarrollado como parte del Bootcamp Full Stack Python. Se pueden realizar mejoras en:

- Diseño de templates

- Integración con bases de datos externas

- Nuevas funcionalidades de productos

- Tests de usuarios y permisos

---

## Autora

**Estefany Rodríguez**  
🔗 [GitHub: @EstefanyRodriguezP](https://github.com/EstefanyRodriguezP)

---

## Licencia
Proyecto open source y libre para fines educativos.