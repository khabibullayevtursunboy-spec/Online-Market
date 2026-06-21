from django.contrib import admin
from .models import Category, Product

from .models import Brand
from django.contrib import admin
from .models import FeaturedCategory  # Yangi modelni chaqiramiz


@admin.register(FeaturedCategory)
class FeaturedCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)


# Agar boshqa modellar import qilingan bo'lsa, yoniga Brand'ni ham yozing

admin.site.register(Brand)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)} # Nom yozilganda slug o'zi avtomat yoziladi

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'is_trending', 'is_best_seller']
    list_filter = ['category', 'is_trending', 'is_best_seller']
    search_fields = ['name', 'description']