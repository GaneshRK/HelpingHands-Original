from django.shortcuts import render
from .models import Product

def product_page(request):
    product = Product.objects.first()  # get the only product
    return render(request, 'products/product_detail.html', {
        'product': product
    })