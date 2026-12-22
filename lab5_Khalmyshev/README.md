
# Лабораторная работа № 5
## Внешний вид шаблона. Директивы. Теги. Фильтры

**Выполнил:** студент группы ПИЖ-б-о-25-1
**Халмышев Мансур Асланбекович**

2026 г.

</div>

---

## 1. Цель работы

Научиться оформлять шаблоны Django с помощью Bootstrap, использовать переменные, теги и фильтры шаблонов, вызывать методы модели из шаблона и выводить изображения.

## 2. Краткая теория

- **Переменная** `{{ имя }}` выводит значение из контекста, атрибут объекта или результат метода без аргументов.
- **Тег** `{% ... %}` управляет логикой шаблона: `for`, `if`, `cycle`, `now`, `load`, `static`.
- **Фильтр** `{{ значение|фильтр }}` преобразует значение: `date`, `truncatewords`, `linebreaks`.
- **Bootstrap** — CSS и JS фреймворк для адаптивной вёрстки. Подключён через CDN (сеть серверов, раздающих файлы).

## 3. Представление и маршрут

Работа продолжает проект новостного сайта из лабораторной работы № 4.

### news/views.py

```python
from django.shortcuts import render

from .models import News


def index(request):
    """Главная страница: список опубликованных новостей."""
    news = News.objects.filter(is_published=True).select_related('category')
    context = {'news': news, 'title': 'Список новостей'}
    return render(request, 'news/index.html', context)
```

### mysite/urls.py

```python
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from news.views import index

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='home'),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

## 4. Ход работы

### 4.1. Исходная страница

![Список новостей без оформления](screenshots/01_before.png)

*Рисунок 1 — Список новостей без оформления*

### 4.2. Подключение Bootstrap и панель навигации

Подключён стартовый шаблон Bootstrap 5.3, в `title` выводится переменная из представления. Вместо `bootstrap.rtl.min.css` из методички взят `bootstrap.min.css`: RTL-версия нужна для языков с письмом справа налево.

![Стартовый шаблон](screenshots/02_starter.png)

*Рисунок 2 — Стартовый шаблон*

![Панель навигации](screenshots/03_navbar.png)

*Рисунок 3 — Панель навигации*

### 4.3. Карточки новостей

![Вывод новостей в карточках](screenshots/04_cards.png)

*Рисунок 4 — Вывод новостей в карточках*

Через админ-панель добавлены текст и фотография, остальные новости заполнены текстом через `manage.py shell`.

![Редактирование новости в админ-панели](screenshots/05_admin_edit.png)

*Рисунок 5 — Редактирование новости в админ-панели*

В заголовке карточки выведена категория: `{{ item.category }}`.

![Категория в карточке](screenshots/06_category.png)

*Рисунок 6 — Категория в карточке*

### 4.4. Метод модели, cycle, forloop.counter, now

В модель `News` добавлен метод `my_func`. Миграция не нужна, так как структура БД не меняется. В шаблоне метод вызывается без скобок.

```python
class News(models.Model):
    """Вторичная модель: новость. Много новостей - одна категория."""
    title = models.CharField(max_length=150, verbose_name='Заголовок')
    content = models.TextField(blank=True, verbose_name='Содержание')
    photo = models.ImageField(upload_to='photos/%Y/%m/%d', blank=True, verbose_name='Фото')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата публикации')
    is_published = models.BooleanField(default=True, verbose_name='Опубликовано')

    # ForeignKey: связь "многие к одному"
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,  # нельзя удалить категорию, пока в ней есть новости
        related_name='news',       # обратный доступ: category.news.all()
        null=True,                 # в БД допускается NULL (в таблице уже есть записи)
        verbose_name='Категория',
    )

    def my_func(self):
        """Метод модели, который вызывается из шаблона."""
        return 'Последние новости'

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-created_at']
```

- `{{ item.my_func }}` выводит результат метода.
- `{% cycle 'text-danger' 'text-success' %}` чередует цвет заголовков.
- `{{ forloop.counter }}` нумерует новости с единицы.
- `{% now 'Y-m-d H:i:s' %}` выводит текущие дату и время.

![Метод модели, чередование цветов, нумерация и текущее время](screenshots/07_tags.png)

*Рисунок 7 — Метод модели, чередование цветов, нумерация и текущее время*

### 4.5. Изображения и фильтры

Если фото есть, выводится `item.photo.url`, иначе статическая заглушка. `truncatewords:50` оставляет 50 слов, `linebreaks` превращает переносы строк в абзацы.

В листинге методички перед этими фильтрами стоит `safe`. Здесь он не используется: `safe` отключает экранирование HTML и при непроверенном тексте открывает возможность XSS-атаки. Обрезка выполняется до `linebreaks`.

![Итоговая страница](screenshots/08_final.png)

*Рисунок 8 — Итоговая страница*

![Итоговая страница целиком](screenshots/09_final_full.png)

*Рисунок 9 — Итоговая страница целиком*

![Узкий экран: раскрытое меню и карточка в один столбец](screenshots/10_mobile.png)

*Рисунок 10 — Узкий экран: раскрытое меню и карточка в один столбец*

## 5. Итоговый шаблон news/templates/news/index.html

```django
{% load static %}
<!doctype html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
          integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
    <title>{{ title }}</title>
</head>
<body>
<nav class="navbar navbar-expand-lg bg-body-tertiary">
    <div class="container-fluid">
        <a class="navbar-brand" href="/">Navbar</a>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent"
                aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarSupportedContent">
            <ul class="navbar-nav me-auto">
                <li class="nav-item"><a class="nav-link" href="/">Главная</a></li>
                <li class="nav-item"><a class="nav-link" href="/admin/news/news/add/">Добавить новость</a></li>
            </ul>
        </div>
    </div>
</nav>
<div class="container mt-3">
    <h1>{{ title }}</h1>
    <p>{% now 'Y-m-d H:i:s' %}</p>
    <div class="row">
        <div class="col-md-12">
            {% for item in news %}
            <div class="card mb-3">
                <div class="card-header">
                    {{ forloop.counter }}.
                    {{ item.my_func }}
                    Категория: {{ item.category }}
                </div>
                <div class="card-body">
                    <div class="d-flex flex-column flex-md-row gap-3">
                        {% if item.photo %}
                            <img src="{{ item.photo.url }}" alt="{{ item.title }}" width="350" height="235" class="img-fluid align-self-start object-fit-cover">
                        {% else %}
                            <img src="{% static 'news/no-photo.png' %}" alt="Нет фото" width="350" height="235" class="img-fluid align-self-start">
                        {% endif %}
                        <div>
                            <h5 class="card-title {% cycle 'text-danger' 'text-success' %}">{{ item.title }}</h5>
                            <div class="card-text">{{ item.content|truncatewords:50|linebreaks }}</div>
                            <a href="#" class="btn btn-primary">Read more...</a>
                        </div>
                    </div>
                </div>
                <div class="card-footer text-muted">{{ item.created_at|date:"Y-m-d H:i:s" }}</div>
            </div>
            {% endfor %}
        </div>
    </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"
        integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script>
</body>
</html>
```

## 6. Вывод

Страница новостей оформлена с помощью Bootstrap: добавлены панель навигации и карточки. Использованы теги `for`, `if`, `cycle`, `now`, `load`, `static`, переменная `forloop.counter`, фильтры `date`, `truncatewords`, `linebreaks`, а также вызов метода модели из шаблона и вывод изображений.

Трудности и решения:

1. На узком экране фото и текст не помещались в одну строку. Добавлены классы `flex-column flex-md-row` и `img-fluid`.
2. Часть кода в методичке рассчитана на Bootstrap 4 (`mr-3`, `media`, `data-toggle`). Использованы аналоги Bootstrap 5: `me-3` или `gap-3`, `d-flex`, `data-bs-toggle`.
