from django.contrib import admin
from django.db import models
from django.forms import TextInput, Textarea
from django_summernote.admin import SummernoteModelAdmin

from .models import Category, Article

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_primary', 'order')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_primary', 'order')

@admin.register(Article)
class ArticleAdmin(SummernoteModelAdmin):
    summernote_fields = ('content',)
    list_display = ('title', 'category', 'is_published', 'is_featured', 'created_at')
    list_filter = ('is_published', 'is_featured', 'category')
    search_fields = ('title', 'summary', 'content')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('is_published', 'is_featured')

    formfield_overrides = {
        models.CharField: {'widget': TextInput(attrs={'size': '80'})},
        models.TextField: {'widget': Textarea(attrs={'rows': 4, 'cols': 80})},
    }

    fieldsets = (
        ('Main Content', {
            'fields': ('title', 'slug', 'category', 'summary', 'content')
        }),
        ('Publishing Options', {
            'fields': ('is_published', 'is_featured', 'reading_time_minutes')
        }),
    )
