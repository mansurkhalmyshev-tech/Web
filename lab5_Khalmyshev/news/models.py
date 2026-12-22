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

    def my_func(self):
        """Метод модели, который вызывается из шаблона."""
        return 'Последние новости'

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-created_at']
