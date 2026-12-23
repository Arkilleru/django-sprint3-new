from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.db.models import Count
from django.urls import reverse
from django.utils.html import format_html

from .models import Category, Location, Post, User

admin.site.empty_value_display = 'Не задано'


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'author_link', 'category_link', 'is_published', 'pub_date',
    )
    list_select_related = ('author', 'category')
    list_filter = ('is_published', 'category', 'author')
    search_fields = ('title', 'description')
    list_editable = ('is_published',)
    fields = (
        'title', 'description', 'author', 'category',
        'location', 'pub_date', 'is_published',
    )

    @admin.display(description='Автор публикации', ordering='author')
    def author_link(self, obj):
        url = reverse('admin:auth_user_change', args=(obj.author_id,))
        return format_html('<a href="{}">{}</a>', url, obj.author)

    @admin.display(description='Категория', ordering='category')
    def category_link(self, obj):
        if obj.category_id is None:
            return None
        url = reverse('admin:blog_category_change', args=(obj.category_id,))
        return format_html('<a href="{}">{}</a>', url, obj.category)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_published')
    list_filter = ('is_published',)
    list_editable = ('is_published',)
    search_fields = ('title',)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published')
    list_filter = ('is_published',)
    list_editable = ('is_published',)
    search_fields = ('name',)


admin.site.unregister(User)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (*BaseUserAdmin.list_display, 'posts_count')

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            post_count=Count('posts'),
        )

    @admin.display(description='Количество постов')
    def posts_count(self, obj):
        return obj.post_count
