from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings # Best practice to reference the User model

class Cuisine(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories" # Fixes 'Categorys' in Admin

    def __str__(self):
        return self.name

class Recipe(models.Model):
    DIFFICULTY_LEVELS = [
        ('Basic', 'Basic'),
        ('Intermediate', 'Intermediate'),
    ]

    title = models.CharField(max_length=200)
    cuisine = models.ForeignKey(Cuisine, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    difficulty = models.CharField(max_length=15, choices=DIFFICULTY_LEVELS, default='Basic')
    ingredients_summary = models.TextField(help_text="Overview of ingredients")
    instructions = models.TextField()
    cooking_time = models.PositiveIntegerField(help_text="Time in minutes")
    safety_tips = models.TextField(blank=True, help_text="Food safety reminders")
    image = models.ImageField(upload_to="recipes/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Ingredient(models.Model):
    """Specific table for the ingredient substitution feature"""
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="recipe_ingredients")
    name = models.CharField(max_length=200)
    quantity = models.CharField(max_length=100)
    substitution = models.CharField(max_length=200, blank=True, help_text="Alternative if unavailable")

    def __str__(self):
        return f"{self.name} ({self.quantity})"

class UserFavorite(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'recipe')

class MealPlan(models.Model):
    MEALTIME_CHOICES = [
        ('Breakfast', 'Breakfast'),
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
        ('Snack', 'Snack'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    date = models.DateField()
    mealtime = models.CharField(max_length=20, choices=MEALTIME_CHOICES)

    def __str__(self):
        return f"{self.mealtime} for {self.user.username} on {self.date}"