# Лабораторная работа № 3. Шаблоны. Админка Django

**Выполнил:** Халмышев Мансур Асланбекович  
**Группа:** ПИЖ-б-о-25-1

## Цель работы

Научиться получать записи из модели Django, передавать их в HTML-шаблон, выводить данные с помощью шаблонных тегов и фильтров, а также настраивать административную панель Django.

## Состав проекта

```text
django_lab3/
├── config/                 # настройки и URL проекта
├── news/                   # приложение новостей
│   ├── migrations/         # миграция модели
│   ├── templates/news/     # HTML-шаблон
│   ├── management/         # команда добавления примеров
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   └── views.py
├── media/photos/           # загружаемые фотографии
├── screenshots/            # иллюстрации интерфейса
├── static/css/style.css
├── manage.py
└── requirements.txt
```

## 1. Установка и запуск

Откройте терминал в папке проекта и выполните команды.

### Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_news
python manage.py createsuperuser
python manage.py runserver
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_news
python manage.py createsuperuser
python manage.py runserver
```

После запуска откройте:

- Главная страница: http://127.0.0.1:8000/
- Админ-панель: http://127.0.0.1:8000/admin/

При создании суперпользователя придумайте собственный логин и пароль. Данные входа в проект не записаны.

## 2. Модель News

В `news/models.py` создана модель `News` со следующими полями:

- `title` — название новости;
- `content` — текст новости;
- `created_at` — дата и время создания;
- `photo` — необязательная фотография (`blank=True`);
- `is_published` — признак публикации.

В классе `Meta` заданы русские названия модели и сортировка новых записей первыми (`ordering = ['-created_at']`).

## 3. Получение данных и рендеринг

В `news/views.py` выполняется запрос к модели:

```python
news = News.objects.filter(is_published=True).order_by('-created_at')
context = {'news': news, 'title': 'Список новостей'}
return render(request, 'news/index.html', context)
```

Функция `render()` передаёт записи в шаблон `news/index.html` через словарь `context`.

## 4. HTML-шаблон

В `news/templates/news/index.html` используются:

- `{{ title }}` — вывод заголовка страницы;
- `{% for item in news %}` — перебор новостей;
- `{% empty %}` — сообщение, если список пуст;
- `{% if item.photo %}` — проверка наличия фотографии;
- `{{ item.created_at|date:'d.m.Y H:i' }}` — форматирование даты;
- `{{ item.content|linebreaksbr }}` — сохранение переносов строк.

## 5. Настройка административной панели

В `news/admin.py` модель зарегистрирована через `@admin.register(News)`. Класс `NewsAdmin` настраивает:

- `list_display` — столбцы списка;
- `list_display_links` — поля-ссылки для редактирования;
- `search_fields` — поиск по названию и содержимому;
- `list_filter` — фильтры по публикации и дате;
- `list_editable` — возможность менять статус публикации в списке.

Модель имеет русские подписи полей, а приложение отображается как «Новости» благодаря `NewsConfig`.

## 6. Миграции и демонстрационные записи

Миграция модели находится в `news/migrations/0001_initial.py`. Команда `python manage.py migrate` создаёт таблицы базы данных. Команда `python manage.py seed_news` добавляет три демонстрационные записи; повторный запуск не создаёт дубликаты по названиям.

## 7. Скриншоты

В папке `screenshots` находятся иллюстративные макеты ожидаемого вида главной страницы и админ-панели. Это не снимки запущенного браузера: для получения фактических скриншотов после запуска проекта откройте страницы по адресам выше и сделайте снимки экрана.

![Главная страница — макет](screenshots/01-home-preview.png)

*Рисунок 1 — пример отображения списка новостей.*

![Админ-панель — макет](screenshots/02-admin-preview.png)

*Рисунок 2 — пример списка новостей в админ-панели.*

![Форма новости — макет](screenshots/03-edit-preview.png)

*Рисунок 3 — пример формы добавления или редактирования новости.*

## Вывод

В ходе лабораторной работы создано Django-приложение новостей. Реализовано получение опубликованных записей из базы данных, передача данных в шаблон через `render()`, форматирование даты и вывод списка с помощью шаблонных тегов. Модель `News` зарегистрирована в административной панели; настроены отображение полей, поиск, фильтрация и редактирование статуса публикации.
