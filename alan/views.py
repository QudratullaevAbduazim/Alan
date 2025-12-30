from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.utils.decorators import method_decorator
from django.views import View

from users.models import Cart, CartItem
from .models import Category, Product


class IndexView(View):
    def get(self, request):
        all_products = Product.objects.all()
        categories = Category.objects.all().order_by('-id')
        latest_products = Product.objects.all().order_by('-id')[:5]

        category_id = request.GET.get('category')
        selected_category_name = None

        if category_id:
            all_products = Product.objects.filter(category_id=category_id)
            try:
                selected_category_name = Category.objects.get(id=category_id).name
            except Category.DoesNotExist:
                selected_category_name = None

        context = {
            'all_products': all_products,
            'latest_products': latest_products,
            'categories': categories,
            'selected_category': int(category_id) if category_id else None,
            'selected_category_name': selected_category_name,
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
    template_name = 'product_detail.html'

    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        return render(request, 'shop-single-product.html', {'product': product})

    def post(self, request, pk):
        if not request.user.is_authenticated:
            return redirect('login')

        product = get_object_or_404(Product, pk=pk)
        quantity = int(request.POST.get('quantity', 1))

        cart, created = Cart.objects.get_or_create(user=request.user)

        CartItem.objects.create(
            cart=cart,
            product=product,
            quantity=quantity
        )

        return redirect('cart')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')