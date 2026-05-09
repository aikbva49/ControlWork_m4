from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

def all_products(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    
    products = Product.objects.filter(category=category)
    return render(request, 'category_products.html', {
        'products': products, 
        'category': category
    })