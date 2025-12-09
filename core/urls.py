from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import *
from Usuarios.views import *
from django.contrib.auth import views as auth_views
import os


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('home',home,name='home'),
    path('', portal, name='portal'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('insertar_cargador/', insertar_cargador, name='insertar_cargador'),
    path('listar_cargadores/', listar_cargadores, name='listar_cargadores'),
    path('insertar_reporte/', insertar_reporte, name='insertar_reporte'),
    path('listar_reportes/', listar_reportes, name='listar_reportes'),
    path('consultar_reporte_cliente/', consultar_reporte_cliente, name='consultar_reporte_cliente'),
    path('cambiar_estado_reporte/<int:pk>/<str:nuevo_estado>/', cambiar_estado_reporte, name='cambiar_estado_reporte'),



    #path('editar_veterinario/<pk>',editar_veterinario,name='editar_veterinario'),
    #path('historial_atenciones/<int:animal_id>/', historial_atenciones, name='historial_atenciones'),
    #cliente
    #path('solicitar/<int:animal_id>/',solicitar_adopcion, name='solicitar_adopcion'),
    #path('mis-solicitudes/', mis_solicitudes, name='mis_solicitudes'),
    # Admin
    #path('gestionar_solicitudes/', gestionar_solicitudes, name='gestionar_solicitudes'),
    #path('cambiar_estadosolicitud/<int:solicitud_id>/<str:nuevo_estado>/', cambiar_estado_solicitud, name='cambiar_estado_solicitud'),
    



#logout
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=os.path.join(settings.BASE_DIR, 'static'))
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
