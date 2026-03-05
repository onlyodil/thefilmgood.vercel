from django.contrib import admin
from .models import Category, Movie

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)} # Ism yozsangiz slug o'zi yoziladi

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'category', 'is_uzbek') # Ro'yxatda nimalar ko'rinsin
    list_filter = ('category', 'year', 'is_uzbek') # Filtrlash oynasi
    search_fields = ('title', 'description') # Qidiruv oynasi
    list_editable = ('category', 'is_uzbek') # Tezkor tahrirlash