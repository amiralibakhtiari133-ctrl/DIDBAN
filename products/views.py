from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect
from .models import Product


def home(request):
    return render(request, 'products/home.html')


def product_list(request):
    products = Product.objects.all()
    favorites = request.session.get("favorites", [])

    return render(request, 'products/product_list.html', {
        'products': products,
        'favorites': favorites
    })


def search_page(request):
    return render(request, 'products/search.html')


def category_page(request):
    return render(request, 'products/categories/category.html')


def profile(request):
    return render(request, 'products/profile.html')


def toggle_favorite(request, product_id):
    if request.method == "POST":
        favorites = request.session.get("favorites", [])

        product_id = str(product_id)

        if product_id in favorites:
            favorites.remove(product_id)
        else:
            favorites.append(product_id)

        request.session["favorites"] = favorites

    return redirect(request.META.get("HTTP_REFERER", "/"))


def favorites_page(request):
    favorites = request.session.get("favorites", [])
    products = Product.objects.filter(id__in=favorites)

    return render(request, "products/favorites.html", {
        "products": products
    })