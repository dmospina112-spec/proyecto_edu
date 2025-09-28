from django.contrib import admin
from django.urls import path, include
from estudiantes.views import inicio  # Importamos la vista de inicio desde estudiantes

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),  # Ruta para la página de inicio de estudiantes
    path('estudiantes/', include('estudiantes.urls')),  # Ruta para las vistas de estudiantes
]
