<div align="center">

# Лабораторная работа № 4
## Связи моделей. Внешний вид шаблона

**Вариант 9.** Новостной сайт: новости и категории

**Выполнил:** студент группы ПИЖ-б-о-25-1
**Халмышев Мансур Асланбекович**

2026 г.

</div>

---

## 1. Цель работы

Освоить создание и настройку связей между моделями Django (ForeignKey, ManyToManyField, OneToOneField), изучить параметры связей (on_delete, related_name, null, blank, default), научиться применять миграции при добавлении связей к существующим моделям и настраивать отображение связанных данных в административной панели Django.

## 2. Теоретическое обоснование

| Поле | Тип связи | Пример | Реализация в БД |
|---|---|---|---|
| `ForeignKey` | многие к одному | много новостей в одной категории | столбец с id во вторичной таблице |
| `ManyToManyField` | многие ко многим | посты и теги | отдельная промежуточная таблица |
| `OneToOneField` | один к одному | пользователь и профиль | внешний ключ с ограничением UNIQUE |

Параметры связей:

- `on_delete` задаёт поведение при удалении связанного объекта (для ForeignKey и OneToOneField): `CASCADE` удаляет зависимые записи, `PROTECT` и `RESTRICT` запрещают удаление (RESTRICT допускает его при общем каскаде), `SET_NULL` записывает NULL, `SET_DEFAULT` записывает значение по умолчанию, `DO_NOTHING` ничего не делает.
- `related_name` — имя для обратного доступа, например `category.news.all()`.
- `null` разрешает хранить NULL в базе данных.
- `blank` разрешает оставлять поле пустым при проверке форм.
- `default` — значение по умолчанию.

## 3. Выбор связи и код моделей

Каждая новость относится к одной категории, а в категории может быть много новостей, поэтому выбран `ForeignKey`. Выбран `on_delete=PROTECT`, чтобы случайное удаление категории не затронуло новости.

### news/models.py

```python
from django.db import models


class Category(models.Model):
    """Первичная модель: категория новостей."""
    title = models.CharField(max_length=150, db_index=True, verbose_name='Наименование')
    # slug - уникальная часть URL
    slug = models.SlugField(max_length=150, unique=True, verbose_name='Slug')
    # blank=True: описание можно не заполнять
    description = models.TextField(blank=True, verbose_name='Описание')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['title']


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

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-created_at']
```

Значения `blank` и `default` у внешнего ключа не заданы намеренно: `blank=False` делает категорию обязательной в формах, а `default` вызвал ошибку миграции (см. раздел 4). `null=True` нужен для записей, созданных до появления связи. Эти параметры используются и в других полях: `blank=True` у `content`, `photo`, `description`; `default=True` у `is_published`.

## 4. Миграции

Сначала создана модель `News` и добавлены шесть записей. Затем добавлены модель `Category` и поле `category`.

![Первая миграция: модель News без категории](screenshots/01_migrate_initial.png)

*Рисунок 1 — Первая миграция: модель News без категории*

При первой попытке поле имело параметр `default=1`. Категории с id=1 ещё не существовало, поэтому нарушалась ссылочная целостность.

![Ошибка IntegrityError при default=1](screenshots/02_migrate_error.png)

*Рисунок 2 — Ошибка IntegrityError при default=1*

Решение: удалить непримененный файл миграции `0002`, убрать `default=1` и создать миграцию заново. В выводе на рисунке 2 показаны последние строки traceback.

![Миграция с моделью Category и внешним ключом](screenshots/03_migrate_category.png)

*Рисунок 3 — Миграция с моделью Category и внешним ключом*

## 5. Структура базы данных

Столбец `category_id` допускает NULL и ссылается на `news_category.id`. Правило `PROTECT` в SQL не записывается: его выполняет сам Django при удалении через ORM.

![Структура таблиц и внешний ключ в SQLite](screenshots/04_db_structure.png)

*Рисунок 4 — Структура таблиц и внешний ключ в SQLite*

## 6. Настройка админ-панели

### news/admin.py

```python
from django.contrib import admin

from .models import Category, News


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'slug', 'news_count')
    list_display_links = ('id', 'title')
    search_fields = ('title',)
    prepopulated_fields = {'slug': ('title',)}  # slug заполняется из названия

    @admin.display(description='Новостей')
    def news_count(self, obj):
        return obj.news.count()  # используется related_name='news'


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'created_at', 'is_published')
    list_display_links = ('id', 'title')
    search_fields = ('title', 'content')
    list_editable = ('is_published',)
    list_filter = ('category', 'is_published')
    list_select_related = ('category',)
```

## 7. Проверка работы через админ-панель

![Главная страница админ-панели](screenshots/05_admin_index.png)

*Рисунок 5 — Главная страница админ-панели*

![Форма добавления категории](screenshots/06_category_add.png)

*Рисунок 6 — Форма добавления категории*

![Проверка обязательного поля «Категория»](screenshots/07_required_error.png)

*Рисунок 7 — Проверка обязательного поля «Категория»*

![Форма добавления новости с фото и категорией](screenshots/08_news_add.png)

*Рисунок 8 — Форма добавления новости с фото и категорией*

Категория обязательна в форме, потому что `blank=False`, хотя в базе допускается NULL. Всем старым новостям категории назначены вручную.

![Список новостей с категорией и фильтрами](screenshots/09_news_list.png)

*Рисунок 9 — Список новостей с категорией и фильтрами*

![Изменение поля «Опубликовано» из списка (list_editable)](screenshots/10_list_editable.png)

*Рисунок 10 — Изменение поля «Опубликовано» из списка (list_editable)*

![Фильтр по категории «Политика»](screenshots/11_filter.png)

*Рисунок 11 — Фильтр по категории «Политика»*

![Поиск по новостям](screenshots/12_search.png)

*Рисунок 12 — Поиск по новостям*

![Список категорий с количеством новостей](screenshots/13_category_list.png)

*Рисунок 13 — Список категорий с количеством новостей*

### Проверка удаления

![PROTECT: категорию с новостями удалить нельзя](screenshots/14_protect.png)

*Рисунок 14 — PROTECT: категорию с новостями удалить нельзя*

![Удаление пустой категории: подтверждение](screenshots/15_delete_empty_confirm.png)

*Рисунок 15 — Удаление пустой категории: подтверждение*

![Пустая категория удалена](screenshots/16_delete_empty_done.png)

*Рисунок 16 — Пустая категория удалена*

Так как выбран `PROTECT`, каскадного удаления нет: категорию с новостями удалить нельзя, а пустую можно.

## 8. Вывод

Созданы две связанные модели `Category` и `News` со связью «многие к одному», настроены параметры связи, выполнены миграции, проверена структура БД. В админ-панели настроены `list_display`, `list_filter`, `list_editable`, `search_fields`, проверены создание, связывание и удаление записей.

Трудности и решения:

1. `IntegrityError` из-за `default=1` при пустой таблице категорий. Ошибочная миграция удалена, параметр убран, миграция создана заново.
2. У старых новостей категория была пустой, а форма требовала её заполнить. Категории назначены через админ-панель.
