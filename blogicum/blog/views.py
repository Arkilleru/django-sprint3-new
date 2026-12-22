from django.shortcuts import get_object_or_404, render

from .constants import HOME_PAGE_POST_LIMIT
from .models import Category, Post


def index(request):
    posts = Post.objects.filter_published()[:HOME_PAGE_POST_LIMIT]

    return render(request, 'blog/index.html', {'post_list': posts})


def post_detail(request, id):
    post = get_object_or_404(
        Post.objects.filter_published(),
        id=id
    )

    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )
    posts = category.posts.filter_published()

    return render(request, 'blog/category.html', {'post_list': posts})
