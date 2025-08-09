from django.urls import path 
from django.conf import settings
from django.conf.urls.static import static
from . import views
from django.contrib import admin
from .views import login_view
from django.shortcuts import redirect

urlpatterns = [
    path('iniciol/', views.inicio_view, name='iniciol'),
    path('alumno/registro/', views.alumno_registro, name='alumno'),
    path('alumno/lista/', views.alumno_lista, name='alumno_lista'),
    path('psicologo/registro/', views.psicologo_registro, name='psicologo'),
    path('tutor/registro/', views.tutor_registro, name='tutor'),
    path('registros_tutores/', views.registros_tutores, name='registros_tutores'),
    path('eliminar_tutor/<int:tutor_id>/', views.eliminar_tutor, name='eliminar_tutor'),
    path('eliminar-alumno/<int:id>/', views.eliminar_alumno, name='eliminar_alumno'),
    path('eliminar_psicologo/<int:id>/', views.eliminar_psicologo, name='eliminar_psicologo'),
    path('admin/loginn/', views.admin_login, name='admin_loginn'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/', admin.site.urls), 
    path('admin_login/', views.admin_login, name='admin_login'),
    path('loginn/', views.login_view, name='loginn'),
    path('', views.inicio_view, name='iniciol'),
    path('', views.home_view, name='home'),
    
    # Ruta para ver todos los registros
    path('registros/', views.lista_registros, name='lista_registros'),
    
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
