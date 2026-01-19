from django.urls import path
from .views import HomeView, RecipeListView, RecipeDetailView, MealPlanCreateView, UserDashboardView, MealPlanDeleteView,  MealPlanUpdateView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('recipes/', RecipeListView.as_view(), name='recipe_list'),
    path('recipe/<int:pk>/', RecipeDetailView.as_view(), name='recipe_detail'),
    path('meal-plan/add/', MealPlanCreateView.as_view(), name='add_meal_plan'),
    path('search/', RecipeListView.as_view(), name='recipe_list'),
    path('meal-plan/add/', MealPlanCreateView.as_view(), name='add_meal_plan'),
    path('dashboard/', UserDashboardView.as_view(), name='dashboard'),
    path('meal-plan/<int:pk>/delete/', MealPlanDeleteView.as_view(), name='delete_meal_plan'),
    path('meal-plan/<int:pk>/edit/', MealPlanUpdateView.as_view(), name='edit_meal_plan'),
    
]