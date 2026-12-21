from django.contrib import admin
from .models import Post, Category, Location

admin.site.empty_value_display = 'Не задано'


class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'is_published', 'pub_date']
    list_filter = ['is_published', 'category', 'author']
    search_fields = ['title', 'description']
    list_editable = ('is_published',)
    fields = ['title', 'description', 'author', 'category',
              'location', 'pub_date', 'is_published']


class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_published']
    list_filter = ['is_published']
    list_editable = ('is_published',)
    search_fields = ['title']


class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_published']
    list_filter = ['is_published']
    list_editable = ('is_published',)
    search_fields = ['name']


admin.site.register(Post, PostAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Location, LocationAdmin)
