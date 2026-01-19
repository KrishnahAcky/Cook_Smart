from django.views.generic import ListView, DetailView, CreateView
from django.views.generic.edit import DeleteView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Recipe, Category, MealPlan, UserFavorite

class HomeView(ListView):
    model = Recipe
    template_name = 'app/home.html'
    context_object_name = 'recipes'
    queryset = Recipe.objects.all().order_by('-created_at')[:6]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context

class RecipeListView(ListView):
    model = Recipe
    template_name = 'app/recipe_list.html'
    context_object_name = 'recipes'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Recipe.objects.filter(
                Q(title__icontains=query) | Q(ingredients_summary__icontains=query)
            )
        return Recipe.objects.all()

class RecipeDetailView(DetailView):
    model = Recipe
    template_name = 'app/recipe_detail.html'
    context_object_name = 'recipe'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Accessing the related_name "recipe_ingredients" from your model
        context['ingredients'] = self.object.recipe_ingredients.all()
        return context

class MealPlanCreateView(LoginRequiredMixin, CreateView):
    model = MealPlan
    fields = ['recipe', 'date', 'mealtime']
    template_name = 'app/mealplan_form.html'
    success_url = '/'  # Redirect home after saving

    def form_valid(self, form):
        # Automatically assign the logged-in user to the meal plan
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_initial(self):
        # Pre-select the recipe if we passed an ID in the URL
        initial = super().get_initial()
        recipe_id = self.request.GET.get('recipe_id')
        if recipe_id:
            initial['recipe'] = recipe_id
        return initial

class UserDashboardView(LoginRequiredMixin, ListView):
    model = MealPlan
    template_name = 'app/dashboard.html'
    context_object_name = 'user_meals'

    def get_queryset(self):
        # Only show meal plans for the logged-in user, sorted by date
        return MealPlan.objects.filter(user=self.request.user).order_by('date')
    
class MealPlanDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = MealPlan
    template_name = 'app/mealplan_confirm_delete.html'
    success_url = reverse_lazy('dashboard')

    def test_func(self):
        # Security: only the owner of the meal plan can delete it
        meal_plan = self.get_object()
        return self.request.user == meal_plan.user
    
class MealPlanUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = MealPlan
    fields = ['date', 'mealtime'] # We only let them change the "When", not the "What"
    template_name = 'app/mealplan_form.html' # Reuse the same form template we made earlier
    success_url = '/dashboard/'

    def test_func(self):
        # Security: Only the owner can edit the meal plan
        meal_plan = self.get_object()
        return self.request.user == meal_plan.user