from django.contrib import admin

# Register your models here.

from .models import cursos
# registrar el modelo Cursos en el admin 
admin.site.register(cursos)
