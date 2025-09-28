from django.urls import path
from . import views

app_name = 'estudiantes'

urlpatterns = [
    path('', views.lista_estudiantes, name='lista'),
    path('nuevo/', views.create_estudiante, name='crear'),
    path('editar/<int:pk>/', views.edit_estudiante, name='editar'),
    path('eliminar/<int:pk>/', views.delete_estudiante, name='eliminar'),
]