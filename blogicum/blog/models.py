from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

SLUG_MAX_LENGTH = 64
TITLE_MAX_LENGTH = 256
NAME_MAX_LENGTH = 256


class PublishedManager(models.Manager):
    """
    Менеджер опубликованных записей блога.

    Включает записи с наступившей датой публикации
    из опубликованных категорий.
    """

    def get_queryset(self):
        """Вернуть записи вместе с автором, категорией и местоположением."""
        return super().get_queryset().filter(
            is_published=True,
            pub_date__lte=timezone.now(),
            category__is_published=True
        ).select_related('author', 'category', 'location')


class BaseModel(models.Model):
    """
    Абстрактная модель BaseModel добавляет общие поля для отслеживания времени:
    created_at (дата создания) и updated_at (дата последнего изменения).
    """

    is_published = models.BooleanField(
        default=True,
        verbose_name='Опубликовано',
        help_text='Снимите галочку, чтобы скрыть публикацию.',
        null=False,
        blank=False
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Добавлено',
        null=False,
        blank=False
    )

    class Meta:
        abstract = True
        ordering = ['-created_at']


class Category(BaseModel):
    """Категория публикаций. Определяет тему поста."""

    title = models.CharField(
        max_length=TITLE_MAX_LENGTH,
        verbose_name='Заголовок',
        null=False,
        blank=False
    )
    description = models.TextField(
        verbose_name='Описание',
        null=False,
        blank=False
    )
    slug = models.SlugField(
        max_length=SLUG_MAX_LENGTH, unique=True,
        verbose_name='Идентификатор',
        help_text='Идентификатор страницы для URL; '
        'разрешены символы латиницы, цифры, дефис и подчёркивание.',
        null=False,
        blank=False
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'


class Location(BaseModel):
    """Географическая метка публикации."""

    name = models.CharField(
        max_length=NAME_MAX_LENGTH,
        verbose_name='Название места',
        null=False,
        blank=False
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'


class Post(BaseModel):
    """
    Публикация в блоге «Блогикум».

    Хранит текст и имя поста, данные об авторе, категории и локации,
    а также правила отображения.

    Attributes:
        title (str): Заголовок поста.
        description (str): Основной текст публикации.
        author (User): Автор публикации.
        category (Category): Тематическая категория, к которой относится пост.
        location (Location, optional): Географическая метка публикации.
        pub_date (datetime): Дата, с которой пост становится видимым юзерам.
    """

    title = models.CharField(
        max_length=TITLE_MAX_LENGTH,
        verbose_name='Заголовок',
        null=False,
        blank=False
    )
    text = models.TextField(verbose_name='Текст', null=False)
    pub_date = models.DateTimeField(
        verbose_name='Дата и время публикации',
        help_text='Если установить дату и время в будущем — '
        'можно делать отложенные публикации.',
        null=False,
        blank=False
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор публикации',
        related_name='posts',
        null=False,
        blank=False
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        verbose_name='Местоположение',
        related_name='posts',
        null=True,
        blank=True
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        verbose_name='Категория',
        related_name='posts',
        null=True,
        blank=False
    )

    objects = models.Manager()
    published = PublishedManager()

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'
