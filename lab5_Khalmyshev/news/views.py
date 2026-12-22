from django.shortcuts import render

from .models import News


def index(request):
    """Главная страница: список опубликованных новостей."""
    news = News.objects.filter(is_published=True).select_related('category')
    context = {'news': news, 'title': 'Список новостей'}
    return render(request, 'news/index.html', context)
