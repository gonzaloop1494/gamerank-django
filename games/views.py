"""
views.py — GameRank

Contiene todas las vistas necesarias para la aplicación:
- Listado y detalle de juegos
- Comentarios, puntuaciones, seguir juegos
- Perfil de usuario y configuración
- Importación desde varias fuentes
- Funcionalidad HTMX y JSON

Cumple con todos los requisitos obligatorios y opcionales del enunciado.
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.csrf import csrf_exempt
from django.template.loader import render_to_string
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponse, Http404, HttpResponseForbidden
from django.conf import settings
from django.db.models import Avg, Count
from django.contrib.admin.views.decorators import staff_member_required
import xml.etree.ElementTree as ET
import requests
from django.contrib import messages
from .models import Game, Comment, UserProfile, RatedGame
from .forms import GameCommentForm, GameRatingForm, PerfilUsuarioForm
from django.contrib.auth.models import User
from datetime import datetime
from .utils import load_games  # ya está importado
from django.db.models import Avg, Count
# --------------------------------------------
# Función auxiliar para validar fechas seguras
# --------------------------------------------
from datetime import datetime

def parse_fecha_segura(texto_fecha):
    try:
        datetime.strptime(texto_fecha, '%Y-%m-%d')
        return texto_fecha
    except Exception:
        return ''  # Devolver cadena vacía si la fecha no es válida


# ----------------------------------------
# 1. PÁGINA PRINCIPAL — Listado de juegos
# ----------------------------------------
from django.shortcuts import render
from .models import Game, UserProfile
from django.contrib.auth.models import User
from .utils import load_games

from django.shortcuts import render

from django.shortcuts import render, redirect

def portada(request):
    if request.user.is_authenticated:
        return redirect('game_list')  # Redirige a la lista de juegos si ya está logueado
    return render(request, 'games/portada.html')

from django.views.decorators.cache import never_cache

@never_cache
def game_list_publica(request):
    games = Game.objects.all()
    genres = Game.objects.values_list('genre', flat=True).distinct().exclude(genre='')
    platforms = Game.objects.values_list('platform', flat=True).distinct().exclude(platform='')

    return render(request, 'games/game_list.html', {
        'games': games,
        'genres': genres,
        'platforms': platforms,
        'followed_game_ids': [],
        'superuser_exists': False,
    })

def game_list(request):
    # Comprobamos si hay superusuario
    superuser_exists = User.objects.filter(is_superuser=True).exists()

    # ⏬ Cargar automáticamente los juegos desde las tres fuentes si no existen
    load_games('XML', 'https://gitlab.eif.urjc.es/cursosweb/2024-2025/final-gamerank/-/raw/main/listado1.xml', 'LIS1-')
    load_games('JSON', 'https://www.freetogame.com/api/games', 'FTG-')
    load_games('JSON', 'https://www.mmobomb.com/api1/games', 'MMO-')

    # ⏬ Obtener todos los juegos desde la base de datos
    games = Game.objects.all()

    # Obtener géneros y plataformas para los filtros (aunque no se usen en esta versión)
    genres = Game.objects.values_list('genre', flat=True).distinct().exclude(genre='')
    platforms = Game.objects.values_list('platform', flat=True).distinct().exclude(platform='')

    # Juegos seguidos por el usuario autenticado
    followed_game_ids = []
    if request.user.is_authenticated:
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        followed_game_ids = list(profile.followed_games.values_list('id', flat=True))

    return render(request, 'games/game_list.html', {
        'games': games,
        'genres': genres,
        'platforms': platforms,
        'followed_game_ids': followed_game_ids,
        'superuser_exists': superuser_exists,
    })

# ----------------------------------------
# 2. DETALLE de un juego
# ----------------------------------------
def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    comments = Comment.objects.filter(game=game).order_by('-date_posted')
    user_rating = None
    followed = False
    alias = None

    if request.user.is_authenticated:
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        followed = profile.followed_games.filter(id=game.id).exists()
        alias = profile.alias
        try:
            user_rating = RatedGame.objects.get(user=profile, game=game).rating
        except RatedGame.DoesNotExist:
            pass

    return render(request, 'games/game_detail.html', {
        'game': game,
        'comments': comments,
        'user_rating': user_rating,
        'followed': followed,
        'alias': alias,
        'comment_form': GameCommentForm(),
        'rating_form': GameRatingForm(initial={'puntuacion': user_rating} if user_rating is not None else None),
    })

# ----------------------------------------
# 3. Comentarios HTMX (listar + añadir + form)
# ----------------------------------------
def game_detail_htmx(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    comments = Comment.objects.filter(game=game).order_by('-date_posted')
    return render(request, 'games/partials/comment_list.html', {'comments': comments})

@login_required
def add_comment_htmx(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    form = GameCommentForm(request.POST)

    if form.is_valid():
        Comment.objects.create(
            game=game,
            author=request.user,
            content=form.cleaned_data['comentario']
        )
        comments = Comment.objects.filter(game=game).order_by('-date_posted')
        return render(request, "games/comment_list.html", context)

    return HttpResponseBadRequest("El comentario no puede estar vacío.")

@login_required
def comment_form_htmx(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    form = GameCommentForm()
    return render(request, 'games/partials/comment_form.html', {'game': game, 'form': form})

# ----------------------------------------
# 4. PUNTUACIÓN de juegos
# ----------------------------------------
from django.db.models import Avg

@login_required
def rate_game(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    form = GameRatingForm(request.POST)
    if form.is_valid():
        rating = form.cleaned_data['puntuacion']

        # Crear o actualizar la valoración
        RatedGame.objects.update_or_create(
            user=profile,
            game=game,
            defaults={'rating': rating}
        )

        # Actualizar media y número de votos
        ratings_qs = RatedGame.objects.filter(game=game)
        game.avg_rating = round(ratings_qs.aggregate(Avg('rating'))['rating__avg'] or 0.0, 1)
        game.vote_count = ratings_qs.count()
        game.save()

        return redirect('game_detail', game_id=game.id)

    return HttpResponseBadRequest("Puntuación inválida.")
# ----------------------------------------
# 5. SEGUIR / DEJAR DE SEGUIR juegos
# ----------------------------------------
@login_required
def toggle_follow_game(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    is_followed = profile.followed_games.filter(id=game.id).exists()

    if is_followed:
        profile.followed_games.remove(game)
    else:
        profile.followed_games.add(game)

    if request.headers.get("HX-Request") == "true":
        html = render_to_string("games/partials/follow_button.html", {
            "game": game,
            "followed": not is_followed,
        })
        return HttpResponse(html)

    return redirect('game_detail', game_id=game.id)

# ----------------------------------------
# 6. PERFIL y CONFIGURACIÓN de usuario
# ----------------------------------------
@login_required
def user_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    ratings = RatedGame.objects.filter(user=profile)
    num_voted = ratings.count()
    avg_rating = ratings.aggregate(Avg('rating'))['rating__avg'] or 0

    return render(request, 'games/user_profile.html', {
        'num_voted': num_voted,
        'avg_rating': round(avg_rating, 2),
    })

@login_required
def user_voted_games(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    ratings = RatedGame.objects.filter(user=profile).select_related('game').order_by('-rating')
    followed_ids = profile.followed_games.values_list('id', flat=True)

    return render(request, 'games/user_voted_games.html', {
        'ratings': ratings,
        'followed_ids': followed_ids,
    })

from django.contrib.auth.decorators import login_required
from .models import UserProfile

@login_required
def user_followed_games(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    games = profile.followed_games.all().order_by('-avg_rating')  # Solo usa el campo ya existente

    return render(request, 'games/user_followed_games.html', {
        'games': games
    })

from .forms import PerfilUsuarioForm
from django.contrib.auth.decorators import login_required

from django.contrib.auth.decorators import login_required
from .forms import PerfilUsuarioForm
from .models import UserProfile

@login_required
def user_settings(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = PerfilUsuarioForm(request.POST)
        if form.is_valid():
            profile.alias = form.cleaned_data['alias']
            profile.font_type = form.cleaned_data['tipo_letra']
            profile.font_size = form.cleaned_data['tamano_letra']
            profile.save()
            return redirect('user_settings')
    else:
        form = PerfilUsuarioForm(initial={
            'alias': profile.alias,
            'tipo_letra': profile.font_type,
            'tamano_letra': profile.font_size,
        })

    return render(request, 'games/user_settings.html', {
        'form': form,
        'profile': profile,
    })

# ----------------------------------------
# 7. LIKE / DISLIKE en comentarios
# ----------------------------------------
@login_required
def like_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    comment.likes += 1
    comment.save()
    return JsonResponse({'likes': comment.likes, 'dislikes': comment.dislikes})

@login_required
def dislike_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    comment.dislikes += 1
    comment.save()
    return JsonResponse({'likes': comment.likes, 'dislikes': comment.dislikes})

# ----------------------------------------
# 8. JSON — Detalles de un juego
# ----------------------------------------
def game_json(request, game_id):
    try:
        game = Game.objects.get(source_id=game_id)
    except Game.DoesNotExist:
        raise Http404("Juego no encontrado")

    data = {
        "id": game.source_id,
        "title": game.title,
        "platform": game.platform,
        "genre": game.genre,
        "developer": game.developer,
        "release_date": game.release_date,
        "description": game.description,
        "comments": game.comments.count()
    }

    return JsonResponse(data)


@staff_member_required
def importar_por_plataforma_formulario(request):
    """Muestra formulario para elegir fuente y plataforma, y lanza la importación"""
    mensaje = None

    if request.method == 'POST':
        fuente = request.POST.get('fuente')
        plataforma = request.POST.get('plataforma')

        if fuente and plataforma:
            url = ""
            prefijo = ""
            if fuente == "freetogame":
                url = f"https://www.freetogame.com/api/games?platform={plataforma}"
                prefijo = "FTG-"
            elif fuente == "mmobomb":
                url = f"https://www.mmobomb.com/api1/games?platform={plataforma}"
                prefijo = "MMO-"
            if url:
                from .utils import load_json
                creados = load_json(requests.get(url).json(), prefijo)
                mensaje = f"Se importaron {creados} juegos desde {fuente} para la plataforma '{plataforma}'."

    return render(request, 'games/importar_por_plataforma.html', {
        'mensaje': mensaje
    })
def importar_juegos_por_plataforma(request):
    fuente = request.GET.get("fuente")
    plataforma = request.GET.get("platform")
    if not fuente or not plataforma:
        return JsonResponse({"error": "Faltan parámetros"}, status=400)

    if fuente == "freetogame":
        url = f"https://www.freetogame.com/api/games?platform={plataforma}"
        prefijo = "FTG-"
    elif fuente == "mmobomb":
        url = f"https://www.mmobomb.com/api1/games?platform={plataforma}"
        prefijo = "MMO-"
    else:
        return JsonResponse({"error": "Fuente inválida"}, status=400)

    creados = load_games("JSON", url, prefijo)
    return JsonResponse({"mensaje": f"Se importaron {creados} juegos de {fuente} para plataforma {plataforma}."})


