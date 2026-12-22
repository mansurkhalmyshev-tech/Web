# Лабораторная работа № 2
## Модели. CRUD.

**Выполнил:** _Халмышев Мансур Асланбекович_
**Группа:** __ПИЖ-б-о-25-1__
**Вариант:** 10
**Язык программирования:** Python / Django

---

## 1. Цель работы
Разработка моделей, освоение процесса миграции данных, изучение принципов работы с базой данных через Django ORM.

## 2. Постановка задачи
1. Создать модель `News` с полями: `title` (CharField), `content` (TextField), `created_at` (DateTimeField), `updated_at` (DateTimeField), `photo` (ImageField), `is_published` (BooleanField).
2. Провести миграции для создания таблицы в базе данных SQLite.
3. Настроить раздачу медиафайлов (загруженных картинок) в режиме разработки.
4. Освоить CRUD-операции через консоль Django (создание, чтение, обновление, удаление записей).
5. Зарегистрировать модель в административной панели Django.

## 3. Ход выполнения работы

### 3.1. Создание модели
В файле `news/models.py` была описана модель `News`. Для работы с изображениями предварительно установлена библиотека `Pillow` (команда `pip install Pillow`).
![Pillow](screenshots/Pillow.png)

```python
from django.db import models

class News(models.Model):
    title = models.CharField(max_length=150, verbose_name="Заголовок")
    content = models.TextField(blank=True, verbose_name="Содержание")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    photo = models.ImageField(upload_to='photos/%Y/%m/%d', blank=True, null=True, verbose_name="Фото")
    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")

    def __str__(self):
        return self.title
```
### 3.2. Миграции

Для применения изменений в базе данных были выполнены команды:
```bash
python manage.py makemigrations
python manage.py migrate
```
В результате в базе данных db.sqlite3 была создана таблица news_news с соответствующими полями.
    
### 3.3. Настройка медиафайлов
В файле settings.py добавлены пути для хранения и доступа к изображениям:

```python
import os

MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'
```
В корневом файле urls.py добавлен маршрут для раздачи медиафайлов в режиме отладки (DEBUG = True):

```python
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### 3.4. Тестирование ORM в консоли Django
Была запущена интерактивная консоль `python manage.py shell`. В ней проверены основные CRUD-операции:

- **Create:** `News.objects.create(title='Новость 1', content='Текст 1')`
- **Read:** `News.objects.all()` (получение всех записей)
- **Update:** изменение атрибута объекта и вызов `save()`
- **Delete:** вызов метода `delete()` у объекта

![CRUD-операции](screenshots/crud.png)

### 3.5. Регистрация в админке
В файле news/admin.py модель зарегистрирована для управления через веб-интерфейс:

```python
from django.contrib import admin
from .models import News

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at', 'is_published')
```

## 4. Результаты работы программы

**Успешное применение миграций:**

![Миграции](screenshots/result1.png)

**Просмотр модели в админке Django (список новостей):**

![Админка](screenshots/result2.png)

**Код модели models.py:**

![models.py](screenshots/result3.png)

## 5. Вывод
В ходе лабораторной работы я научился создавать модели в Django, описывать типы полей и их параметры (например, auto_now_add для дат и upload_to для картинок). Я освоил механизм миграций, который позволяет автоматически создавать и изменять структуру таблиц в базе данных. Также я изучил основы работы с Django ORM через консоль и настроил отображение медиафайлов. В завершение я зарегистрировал модель в админке и успешно добавил тестовую новость через веб-интерфейс.

## 6. Ссылка на Git-репозиторий
Ссылка: https://github.com/mansurkhalmyshev-tech/Web