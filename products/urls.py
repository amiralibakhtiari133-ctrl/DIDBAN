from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('search/', views.search_page, name='search_page'),
    path('category/', views.category_page, name='category_page'),
    path('profile/', views.profile, name='profile'),
    path('favorites/', views.favorites_page, name='favorites'),
    path('favorite/<int:product_id>/', views.toggle_favorite, name='toggle_favorite'),
]