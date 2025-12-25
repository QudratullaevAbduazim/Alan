from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import Category, Product


class IndexView(View):
    def get(self, request):
        all_products = Product.objects.all()
        latest_products = Product.objects.all().order_by('-id')[:5]
        context = {
            'all_products': all_products,
            'latest_products': latest_products,
        }
        return render(request, 'index.html', context)


class ShopListView(View):
    def get(self, request):
        products = Product.objects.all().prefetch_related('product_images')
        categories = Category.objects.all()
        category_id = request.GET.get('cat')
        if category_id:
            products = products.filter(category_id=category_id)

        context = {
            'products': products,
            'categories': categories,
        }
        return render(request, 'shop-list.html', context)




class ProductDetailView(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        related_products = Product.objects.filter(category=product.category).exclude(pk=pk)[:4]
        context = {
            'product': product,
            'extra_images': product.product_images.all(),
            'extras': product.extras.all(),
            'related_products': related_products,
        }
        return render(request, 'shop-single-product.html', context)

def contact(request):
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')