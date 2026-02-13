from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

# Opciones para el tipo de letra que el usuario puede seleccionar
FONT_CHOICES = [
    ('Arial', 'Arial'),
    ('Georgia', 'Georgia'),
    ('Courier', 'Courier'),
    ('Verdana', 'Verdana'),
]

# Opciones para el tamaño de letra que el usuario puede seleccionar
SIZE_CHOICES = [
    ('small', 'Pequeño'),
    ('medium', 'Mediano'),
    ('large', 'Grande'),
    ('x-large', 'Muy grande'),
]

# Modelo que representa un videojuego
class Game(models.Model):
    id = models.CharField(max_length=100, unique=True, primary_key=True)  # ID con prefijo de fuente
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    genre = models.CharField(max_length=100, blank=True)
    platform = models.CharField(max_length=100, blank=True)
    developer = models.CharField(max_length=100, blank=True)
    publisher = models.CharField(max_length=100, blank=True)
    release_date = models.DateField(blank=True, null=True)
    freetogame_profile_url = models.URLField(blank=True, null=True)
    game_url = models.URLField(blank=True, null=True)
    thumbnail = models.URLField(blank=True, null=True)

    # Campos agregados desde APIs (opcionales)
    avg_rating = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True)
    vote_count = models.IntegerField(default=0)

    def __str__(self):
        return self.title

# Comentarios de usuarios en los juegos
class Comment(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)
    likes = models.PositiveIntegerField(default=0)
    dislikes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Comentario de {self.author.username} en {self.game.title}"

# Valoraciones de los juegos hechas por usuarios
class RatedGame(models.Model):
    user = models.ForeignKey('UserProfile', on_delete=models.CASCADE, related_name='rated_games')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='rated_by')
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(0), MaxValueValidator(5)])

    class Meta:
        unique_together = ('user', 'game')

    def __str__(self):
        return f"{self.user.user.username} puntuó {self.game.title} con {self.rating}"

# Perfil extendido del usuario para configuración y juegos seguidos
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    alias = models.CharField(max_length=100, blank=True)
    font_type = models.CharField(max_length=20, choices=FONT_CHOICES, default='Arial')
    font_size = models.CharField(max_length=20, choices=SIZE_CHOICES, default='medium')
    followed_games = models.ManyToManyField(Game, related_name='followers', blank=True)

    def __str__(self):
        return f"Perfil de {self.user.username}"