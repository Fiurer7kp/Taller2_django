from django.urls import path
from . import views

app_name = 'solicitudes'

urlpatterns = [
    path('nueva/', views.crear_solicitud, name='crear'),
    path('confirmacion/', views.confirmacion_solicitud, name='confirmacion'),
]
