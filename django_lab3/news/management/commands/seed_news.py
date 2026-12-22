from django.core.management.base import BaseCommand
from news.models import News

class Command(BaseCommand):
    help = 'Добавляет несколько демонстрационных новостей'

    def handle(self, *args, **options):
        samples = [
            ('Открытие учебного проекта', 'Подготовлена демонстрационная новостная страница на Django.'),
            ('Работа с шаблонами', 'Данные модели передаются в HTML-шаблон через контекст функции render().'),
            ('Админ-панель Django', 'Записи можно создавать, изменять, искать и фильтровать через административную панель.'),
        ]
        for title, content in samples:
            News.objects.get_or_create(title=title, defaults={'content': content, 'is_published': True})
        self.stdout.write(self.style.SUCCESS('Демонстрационные новости добавлены.'))
