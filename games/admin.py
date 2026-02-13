from django.contrib import admin
from .models import Game, Comment, RatedGame, UserProfile


# Registro del modelo Game en el panel de administración
@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    # Campos que se mostrarán en la lista de juegos
    list_display = ['title', 'genre', 'platform', 'release_date']

    # Permite buscar por estos campos desde el buscador del admin
    search_fields = ['title', 'genre', 'platform', 'developer']

    # (Opcional) Ordenar juegos por fecha de lanzamiento descendente
    ordering = ['-release_date']


# Registro del modelo Comment en el panel de administración
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    # Muestra autor, contenido y fecha del comentario
    list_display = ['author', 'content', 'date_posted', 'likes', 'dislikes']

    # Permite buscar comentarios por contenido o autor
    search_fields = ['content', 'author__username']

    # Permite filtrar comentarios por fecha
    list_filter = ['date_posted']


# Registro del modelo RatedGame en el panel de administración
@admin.register(RatedGame)
class RatedGameAdmin(admin.ModelAdmin):
    # Muestra quién puntuó qué juego y con qué nota
    list_display = ['user', 'game', 'rating']

    # Permite filtrar valoraciones por la puntuación
    list_filter = ['rating']


# Registro del perfil de usuario en el panel de administración
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    # Muestra el usuario, alias y configuración visual personalizada
    list_display = ['user', 'alias', 'font_type', 'font_size']