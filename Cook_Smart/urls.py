from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # 1. This handles login.html and logout logic automatically
    path('accounts/', include('django.contrib.auth.urls')), 
    # 2. This handles your custom signup view
    path('accounts/', include('accounts.urls')), 
    # 3. This handles your recipe application
    path('', include('app.urls')), 
]