from django.urls import path
from . import views
urlpatterns = [
    path('categories/', views.category_list, name='category_list'),
    path('products/', views.all_products, name='all_products'),
    path('categories/<int:category_id>/', views.category_products, name='category_products'),
]