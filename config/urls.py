from django.contrib import admin
from django.urls import path, include
from products.views import home, profile

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('profile/', profile, name='profile'),
    path('products/', include('products.urls')),
]