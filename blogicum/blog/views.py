from django.shortcuts import render, get_object_or_404
from .models import Post, Category


def index(request):
    """Отобразить главную страницу блога с лентой до пяти публикаций."""
    template = 'blog/index.html'
    posts = Post.published.all()[:5]

    context = {'post_list': posts}
    return render(request, template, context)


def post_detail(request, id):
    """
    Отобразить страницу опубликованной записи.

    Args:
        request (HttpRequest): Входящий HTTP-запрос.
        id (int): Идентификатор записи.

    Raises:
        Http404: Запись отсутствует или скрыта из публичного доступа.
    """
    template = 'blog/detail.html'
    post = get_object_or_404(
        Post.published.all(),
        id=id
    )

    context = {'post': post}
    return render(request, template, context)


def category_posts(request, category_slug):
    """
    Отобразить опубликованные записи выбранной категории.

    Args:
        request (HttpRequest): Входящий HTTP-запрос.
        category_slug (str): Идентификатор категории в URL.

    Raises:
        Http404: Категория отсутствует или снята с публикации.
    """
    template = 'blog/category.html'
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )

    posts = Post.published.filter(category=category)

    context = {'post_list': posts}
    return render(request, template, context)
