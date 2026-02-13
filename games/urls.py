from django.urls import path
from . import views



urlpatterns = [
    path('publicos/', views.game_list_publica, name='game_list_publica'),

    # ----------------------------------------
    # 1. Página principal — Listado de juegos
    # ----------------------------------------
    path('', views.game_list, name='game_list'),

    # ----------------------------------------
    # 2. Detalle de un juego
    # ----------------------------------------
    path('juego/<str:game_id>/', views.game_detail, name='game_detail'),

    # ----------------------------------------
    # 3. Vista JSON — Detalles de un juego (Funcionalidad obligatoria)
    # ----------------------------------------
    path('juego/<str:game_id>.json', views.game_json, name='game_json'),

    # ----------------------------------------
    # 4. Comentarios con HTMX (Funcionalidad opcional)
    # ----------------------------------------
    # Listado de comentarios (parcial HTMX)
    path('juego/<str:game_id>/comentarios/', views.game_detail_htmx, name='game_detail_htmx'),

    # Formulario de nuevo comentario (parcial HTMX)
    path('juego/<str:game_id>/comentarios/form/', views.comment_form_htmx, name='comment_form_htmx'),

    # Envío de comentario (HTMX)
    path('juego/<str:game_id>/comentarios/add/', views.add_comment_htmx, name='add_comment_htmx'),

    # ----------------------------------------
    # 5. Puntuar un juego
    # ----------------------------------------
    path('juego/<str:game_id>/puntuar/', views.rate_game, name='rate_game'),

    # ----------------------------------------
    # 6. Seguir o dejar de seguir un juego
    # ----------------------------------------
    path('juego/<str:game_id>/seguir/', views.toggle_follow_game, name='toggle_follow_game'),

    # ----------------------------------------
    # 7. Perfil de usuario (Funcionalidad opcional)
    # ----------------------------------------
    path('perfil/', views.user_profile, name='user_profile'),

    # Juegos votados por el usuario
    path('perfil/votados/', views.user_voted_games, name='user_voted_games'),

    # Juegos seguidos por el usuario
    path('perfil/seguidos/', views.user_followed_games, name='user_followed_games'),

    # Configuración del perfil de usuario
    path('perfil/configuracion/', views.user_settings, name='user_settings'),

    # ----------------------------------------
    # 8. Likes y Dislikes en comentarios (Funcionalidad opcional)
    # ----------------------------------------
    path('comentario/<int:comment_id>/like/', views.like_comment, name='like_comment'),
    path('comentario/<int:comment_id>/dislike/', views.dislike_comment, name='dislike_comment'),
    path('importar_por_plataforma/', views.importar_por_plataforma_formulario, name='importar_por_plataforma'),
    path("procesar_importacion/", views.importar_juegos_por_plataforma, name="importar_juegos_por_plataforma"),
]