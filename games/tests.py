import json

from django.test import TestCase, Client
from django.urls import reverse
from .models import Game, Comment, UserProfile
from django.contrib.auth.models import User

class UserInteractionTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.profile, _ = UserProfile.objects.get_or_create(user=self.user)

        self.game = Game.objects.create(
            id='LIS1-9999',
            title='Juego de Prueba',
            genre='Acción',
            platform='PC',
            developer='Dev',
            release_date='2024-01-01',
            description='Descripción de prueba',
            thumbnail='https://via.placeholder.com/300'
        )

    def test_comment_and_rating_submission(self):
        logged_in = self.client.login(username='testuser', password='12345')
        self.assertTrue(logged_in)

        # Enviar puntuación (campo correcto: puntuacion)
        response_rating = self.client.post(
            reverse('rate_game', args=[self.game.id]),
            {'puntuacion': 4}
        )
        self.assertEqual(response_rating.status_code, 302)

        # Enviar comentario (campo correcto: comentario)
        response_comment = self.client.post(
            reverse('add_comment_htmx', args=[self.game.id]),
            {'comentario': 'Comentario de prueba'},
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response_comment.status_code, 200)
        self.assertTrue(self.game.comment_set.filter(content='Comentario de prueba').exists())

    def test_user_profile_form(self):
        logged_in = self.client.login(username='testuser', password='12345')
        self.assertTrue(logged_in)

        response = self.client.post(
            reverse('user_settings'),
            {
                'alias': 'nuevoalias',
                'tipo_letra': 'Arial',
                'tamano_letra': '18px'
            }
        )
        self.assertEqual(response.status_code, 302)
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.alias, 'nuevoalias')
        self.assertEqual(self.profile.font, 'Arial')
        self.assertEqual(self.profile.fontsize, '18px')

    def test_follow_and_unfollow_game(self):
        logged_in = self.client.login(username='testuser', password='12345')
        self.assertTrue(logged_in)

        # Seguir juego
        follow = self.client.post(reverse('toggle_follow_game', args=[self.game.id]))
        self.assertEqual(follow.status_code, 200)
        self.assertTrue(self.profile.followed_games.filter(id=self.game.id).exists())

        # Dejar de seguir juego
        unfollow = self.client.post(reverse('toggle_follow_game', args=[self.game.id]))
        self.assertEqual(unfollow.status_code, 200)
        self.assertFalse(self.profile.followed_games.filter(id=self.game.id).exists())