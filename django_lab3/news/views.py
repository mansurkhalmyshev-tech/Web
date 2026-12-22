from django.shortcuts import render
from .models import News


def index(request):
    news = News.objects.filter(is_published=True).order_by('-created_at')
    context = {'news': news, 'title': 'Список новостей'}
    return render(request, 'news/index.html', context)
