from .models import Game, Comment, RatedGame, UserProfile

def footer_stats(request):
    context = {
        'total_games': Game.objects.count(),
        'total_comments': Comment.objects.count(),
        'voted_count': 0,
        'user_comments': 0,
    }

    if request.user.is_authenticated:
        try:
            profile = UserProfile.objects.get(user=request.user)
            context['voted_count'] = RatedGame.objects.filter(user=profile).count()
        except UserProfile.DoesNotExist:
            context['voted_count'] = 0

        context['user_comments'] = Comment.objects.filter(author=request.user).count()
        context['user_voted_games'] = RatedGame.objects.filter(user=profile).count()

    return context