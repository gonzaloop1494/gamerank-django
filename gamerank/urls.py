from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static
from games.views import portada
urlpatterns = [
    # Panel de administración de Django
    path('admin/', admin.site.urls),

    # Login y logout usando plantillas personalizadas
    path('login/', auth_views.LoginView.as_view(template_name='games/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),

    # Página principal (lista de juegos) y demás vistas de la app


    path('', portada, name='portada'),
    path('juegos/', include('games.urls')),  # Ruta interna para el resto de vistas

    # Página de ayuda estática
    path('ayuda/', TemplateView.as_view(template_name='games/ayuda.html'), name='ayuda'),
]

# Solo necesario si sirves archivos estáticos en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)