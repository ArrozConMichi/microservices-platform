from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

# Registramos nuestro modelo User con el configurador de UserAdmin de Django
# Esto es vital para que las contraseñas se manejen correctamente en el panel.
admin.site.register(User, UserAdmin)