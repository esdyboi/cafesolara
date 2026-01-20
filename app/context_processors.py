
from .models import HeroSection


def hero_content(request):

    return {
        'hero': HeroSection.objects.first()
    }
