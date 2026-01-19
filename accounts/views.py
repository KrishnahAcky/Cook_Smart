from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.messages.views import SuccessMessageMixin

class SignUpView(SuccessMessageMixin, CreateView):
    form_class = UserCreationForm
    # This points to the new location you requested
    template_name = 'registration/signup.html' 
    # Redirect to login page after successful registration
    success_url = reverse_lazy('login') 
    success_message = "Your account was created successfully. You can now login."