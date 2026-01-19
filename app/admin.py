from django.contrib import admin
from .models import Cuisine, Category, Recipe, Ingredient, MealPlan, UserFavorite

# This allows you to add ingredients while you are on the Recipe page
class IngredientInline(admin.TabularInline):
    model = Ingredient
    extra = 3

class RecipeAdmin(admin.ModelAdmin):
    inlines = [IngredientInline]
    list_display = ('title', 'cuisine', 'category', 'difficulty', 'created_at')
    list_filter = ('cuisine', 'category', 'difficulty')
    search_fields = ('title', 'ingredients_summary')

admin.site.register(Cuisine)
admin.site.register(Category)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(MealPlan)
admin.site.register(UserFavorite)